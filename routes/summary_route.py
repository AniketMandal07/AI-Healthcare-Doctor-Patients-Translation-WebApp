from fastapi import APIRouter
from pydantic import BaseModel

from backend.database import conversations_collection
from services.summary_service import create_medical_summary

router = APIRouter()

class SummaryRequest(BaseModel):
    conversation_id: str

@router.post("/generate")
def generate_conversation_summary(data: SummaryRequest):
    # Step 1 - Fetch conversation
    conversation = conversations_collection.find_one({"_id": data.conversation_id})
    
    if not conversation or "messages" not in conversation:
        return {"error": "Conversation not found"}
    
    # Step 2 - Create summary
    summary = create_medical_summary(conversation["messages"])
    
    # Step - Save summary
    conversations_collection.update_one(
        {"_id": data.conversation_id},
    {"$set": {"summary": summary}}
    )
    
    # Step 4 - Return to DB
    return {"Summary": summary}

@router.get("/")
def summary_test():
    return {"message": "Summary route is working"}