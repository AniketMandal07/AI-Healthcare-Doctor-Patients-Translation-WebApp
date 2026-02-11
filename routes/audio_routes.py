from fastapi import APIRouter, UploadFile, File, Form
from datetime import datetime
import os 
import uuid

from services.speech_service import transcribe_audio
from services.ai_service import translate_text
from backend.database import conversations_collection


router = APIRouter()  
UPLOAD_FOLDER = "audio_uploads" 
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post("/upload")
async def upload_audio(
    conversation_id: str = Form(...),
    sender: str = Form(...),
    target_language: str = Form(...),
    file: UploadFile = File(...)
):
    # Step 1 - Save audio locally
    filename = f"{uuid.uuid4()}.wav"
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
        
    # Step 2 - Convert speech to text 
    transcript = transcribe_audio(file_path)
    
    # Step 3 - Translate 
    translated = translate_text(transcribe_audio,target_language)
    
    # Step 4 - Store in DB 
    message = {
        "sender": sender,
        "original_text": transcript,
        "translated_text": translated,
        "audio_url": file_path,
        "timestamp": datetime.utcnow()
        
        
    }
    
    conversations_collection.update_one(
        {"_id": conversation_id},
        {"$push": {"messages": message}},
        upsert=True
    )
    
    # Step 5 - Return to frontend
    return {
        "transcript": transcript,
        "translated_text": translated,
        "audio_url": file_path,
        "timestamp": message["timestamp"]
    }

@router.get("/")
def audio_test():
    return {"message": "Audio route is working"}