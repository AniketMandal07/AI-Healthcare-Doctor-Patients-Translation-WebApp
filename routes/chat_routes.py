from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime

from services.ai_service import translate_text
from  backend.database import conversations_collection

router = APIRouter()

@router.get("/")
def chat_test():
    return {"message": "Chat route is working"}

# Request format from frontend 
class ChatMessage(BaseModel):
    conversation_id: str
    sender: str 
    original_text: str 
    target_language: str
    
@router.post("/send")
def send_message(data: ChatMessage):
    # Step 1-- Translate
    translated = translate_text(data.original_text, data.target_language)
    
    # Step 2-- Build message object 
    message = {
        "sender": data.sender,
        "original_text": data.original_text,
        "translated_text": translated,
        "audio_url": None,
        "timestamp": datetime.utcnow()
    }
    
    # Step 3-- Save to DB
    conversations_collection.update_one(
        {"_id": data.conversation_id},
        {"$push": {"messages": message}},
        upsert=True
    )
    
    # Step 4-- Send response back 
    return {
        "original_text": data.original_text,
        "translated_text": translated,
        "timestamp": message['timestamp']
    }
    
@router.post("/send")
def send_message(data: ChatMessage):
    return {
        "original_text": data.original_text,
        "translated_text": f"[{data.target_language}] {data.original_text}"
    }
