import os 
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

from backend.config import GROQ_API_KEY


llm = ChatGroq(groq_api_key=GROQ_API_KEY,
               model_name="llama3-8b-8192"
)

def translate_text(text: str, target_language: str) ->str:
    messages = [
        SystemMessage(content="You are a medicall Translator."),
        HumanMessage(content=f"Translate this into {target_language}: {text}")
    ]
    
    response = llm.invoke(messages)
    return response.content.strip()

def detect_language(text: str) -> str:
    messages = [
        HumanMessage(content=f"What language is this text? Reply with only language name:/n{text}")
    ]
    response = llm.invoke(messages)
    return response.content.strip()

def generate_summary(conversation_text:str) -> str:
    messages = [
        SystemMessage(content="You are a clinical assistant summarizing medical consultations."),
        HumanMessage(content=f"""
        Summarize the following doctor-patient conversation.
        
        Extract clearly:
        - Symptoms
        - Diagnosis
        - Medications
        - Follow-up instructions
        
        Conversation:
        {conversation_text}
        """)
    ]
    
    response = llm.invoke(messages)
    return response.content.strip()

