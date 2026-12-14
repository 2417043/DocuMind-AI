
from fastapi import FastAPI, UploadFile, File, HTTPException
from services.pdf_processor import extract_text_from_pdf
from services.text_chunker import chunk_pages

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


# PDF upload and text extraction endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Check file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Read uploaded file
    file_bytes = await file.read()

    # Check file signature
    if not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # Limit upload size to 20 MB
    if len(file_bytes) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be smaller than 20 MB"
        )

    try:
        # Extract text from PDF
        extracted_pages = extract_text_from_pdf(file_bytes)

        # Divide extracted text into chunks
        chunks = chunk_pages(extracted_pages)

        # Calculate total characters
        total_text = "\n".join(
            page["text"] for page in extracted_pages
        )

        # Return PDF details, pages, and chunks
        return {
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "total_characters": len(total_text),
            "total_chunks": len(chunks),
            "pages": extracted_pages,
            "chunks": chunks
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read PDF file"
        )
