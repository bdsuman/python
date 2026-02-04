from fastapi import FastAPI
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Create FastAPI application instance
app = FastAPI(title=os.getenv("APP_NAME", "FastAPI Lab 1"))

@app.get("/ping")
def ping():
    return {"status": "ok", "message": "pong"}

@app.get("/hello/{name}")
def hello(name: str, greeting: str = "Hello", mobile: int = 0):
    return {"message": f"{greeting}, {name}, Phone: {mobile}!"}
