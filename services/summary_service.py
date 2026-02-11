from services.ai_service import generate_summary

def create_medical_summary(messages):
    full_text = ""
    for msg in messages: 
        full_text += f"{msg['sender'].upper()}: {msg['original_text']}\n"
        
    summary = generate_summary(full_text)
    return summary