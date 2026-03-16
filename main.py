from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()
MONGODB_URI = os.getenv("MONGODB_URI")
app = FastAPI()
client = MongoClient(MONGODB_URI)
db = client["chat"]
collection = db["chat"]


class Message(BaseModel):
    username: str
    message: str


@app.get("/")
async def root():
    return {"message": "hello world!"}


@app.post("/chat")
async def createMessage(message: Message):
    result = collection.insert_one(message.model_dump())
    return {
        "id": str(result.inserted_id),
        "username": message.username,
        "message": message.message,
    }
