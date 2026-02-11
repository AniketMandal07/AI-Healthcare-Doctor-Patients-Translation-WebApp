from services import ai_service
from langchain_core.messages import HumanMessage, SystemMessage
import os 
from langchain_groq import ChatGroq
from backend.config import GROQ_API_KEY

llm = ChatGroq(groq_api_key=GROQ_API_KEY,
               model_name="llama-3.1-8b-instant"
)


def translate_text(text: str, target_language: str) ->str:
    messages = [
        SystemMessage(content="You are a medicall Translator."),
        HumanMessage(content=f"Translate this into {target_language}: {text}")
    ]
    
    response = llm.invoke(messages)
    return response.content.strip()


print(translate_text("I have a chest pain", "Hindi"))