from pymongo import MongoClient
from backend.config import MONGODB_URI   # 👈 important fix

try:
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    client.server_info()  # forces a connection test
    print("✅ MongoDB connected")
except Exception as e:
    print("❌ MongoDB connection failed:", e)
    client = None

db = client["healthcare_translation_app"] if client else None
conversations_collection = db["conversations"] if db else None
