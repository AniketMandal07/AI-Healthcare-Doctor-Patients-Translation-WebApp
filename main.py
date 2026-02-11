from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.chat_routes import router as chat_router
from routes.audio_routes import router as audio_router 
from routes.summary_route import router as summary_router 
from routes.search_route import router as search_router 

app = FastAPI()

# CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register route groups 
app.include_router(chat_router, prefix="/chat", tags=["Chat"])
app.include_router(audio_router, prefix="/audio", tags=["Audio"])
app.include_router(summary_router, prefix="/summary", tags=['Summary'])
app.include_router(search_router, prefix="/search", tags=["Search"])

@app.get("/")
def home():
    return {"message": "Healthcare Translation API Running"}

