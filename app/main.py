
from fastapi import FastAPI

from app.api.messages import router as messages_router
from app.api.tickets import router as tickets_router


app = FastAPI(
    title="AI-Powered Conversational Support & Resolution Engine",
    description="An AI-powered customer support and resolution platform.",
    version="1.0.0"
)

app.include_router(messages_router)
app.include_router(tickets_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to the AI-Powered Conversational Support & Resolution Engine!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Application is running successfully"
    }
