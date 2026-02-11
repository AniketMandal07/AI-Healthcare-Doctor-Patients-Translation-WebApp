from fastapi import APIRouter, Query
from backend.database import conversations_collection

router = APIRouter()

def highlight_text(text, keyword):
    return text.replace(keyword, f"**{keyword}**")

@router.get("/")
def search_conversations(q: str= Query(...)):
    results = []
    
    conversations = conversations_collection.find({})
    
    for convo in conversations:
        messages = convo.get("messages", [])
        
        for i, msg in enumerate(messages):
            if q.lower() in msg["original_text"].lower():
                
                context = messages[max(0, i-1): i+2]
                
                highlighted_context = []
                for c in context:
                    highlighted_context.append({
                        "sender": c["sender"],
                        "text": highlight_text(c["original_text"], q),
                        "timestap": c["timestamp"]
                    })
                    
                results.append({
                    "conversation_id": convo["_id"],
                    "match_in_message": highlight_text(msg["original_text"], q),
                    "context": highlighted_context
                })
                return {"results": results}

@router.get("/")
def search_test():
    return {"message": "Search route is working"}