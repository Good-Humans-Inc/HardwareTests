from fastapi import FastAPI, UploadFile, File
import uvicorn
import tempfile
import whisper
import json

app = FastAPI()
model = whisper.load_model("base")  # or use faster 'tiny' model

@app.post("/process-audio/")
async def process_audio(file: UploadFile = File(...)):
    # Save file to temp
    temp_audio = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    temp_audio.write(await file.read())
    temp_audio.flush()

    # Transcribe audio
    result = model.transcribe(temp_audio.name)
    transcript = result["text"].lower()
    print("Transcript:", transcript)

    # Emotion classification logic
    expression = "default"
    if "baby milu" in transcript:
        if any(word in transcript for word in ["love", "happy", "yay"]):
            expression = "happy"
        elif any(word in transcript for word in ["angry", "mad", "hate"]):
            expression = "angry"
        elif any(word in transcript for word in ["please", "beg"]):
            expression = "begging"
        else:
            expression = "default"

    return { "expression": expression }
