
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="DocuMind AI",
    description="Intelligent Document Assistant using LLM and RAG",
    version="1.0.0"
)

# First API endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind AI!",
        "status": "Backend is running"
    }


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DocuMind AI"
    }


# About endpoint
@app.get("/about")
def about():
    return {
        "project": "DocuMind AI",
        "technology": "FastAPI + Python + LLM",
        "purpose": "Ask questions about PDF documents"
    }
