from fastapi import FastAPI, UploadFile, File, HTTPException
from image_module.image_analyzer import prepare_image
from audio_module.audio_processor import validate_audio, transcribe_audio
from video_module.video_analyzer import extract_frames, summarize_video
from image_module.ai_image_caption import analyze_image
import uuid
path = f"uploads/{uuid.uuid4()}.jpg"
app = FastAPI(title="Multimodal AI Assistant")


@app.get("/")
def home():
    return {"message":"Multimodal AI Assistant is running"}

@app.post("/analyze-image")
async def image_analysis(file: UploadFile = File(...)):
    content = await file.read()

    if not content:
        raise HTTPException(status_code=400, detail="Uploaded image is empty")

    try:
      result = prepare_image(content)
    except Exception as e:
      raise HTTPException(status_code=400, detail="Invalid image file")

    path = "uploads/temp_image.jpg"

    with open(path, "wb") as f:
        f.write(content)

    caption = analyze_image(path)

    return {
        "caption": caption,
        "width": result["width"],
        "height": result["height"]
    }

@app.post("/upload-audio")
async def upload_audio(file: UploadFile = File(...)):
    content = await file.read()
    if not file.filename.lower().endswith((".wav", ".mp3", ".m4a")):
     raise HTTPException(
        status_code=400,
        detail="Uploaded audio is empty"
    )

    try:
        result = validate_audio(content, file.filename)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))    
    path = f"uploads/{uuid.uuid4()}{result['format']}"

    with open(path, "wb") as f:
        f.write(content)

    transcription = transcribe_audio(path)

    return {
        "filename": file.filename,
        "format": result["format"],
        "transcription": transcription
    }


@app.post("/analyze-video")
async def analyze_video(file: UploadFile = File(...)):
    import os

    content = await file.read()
    if not file.filename.lower().endswith(".mp4"):
      raise HTTPException(
        status_code=400,
        detail="Uploaded video is empty"
    )

    path = os.path.join("uploads", f"{uuid.uuid4()}.mp4")
    with open(path, "wb") as f:
        f.write(content)

    saved_size = os.path.getsize(path)

    try:
      frames = extract_frames(path)
    except ValueError as e:
      raise HTTPException(status_code=400, detail=str(e))
    summary = summarize_video(frames)
    return {
        "message": "Video processed successfully",
        "uploaded_size": saved_size,
        "total_frames_extracted": len(frames),
        "summary":summary,
        "frames": frames
        
    }