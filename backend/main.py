from services.summarizer import summarize_document
from services.llm_service import generate_answer
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from pydantic import BaseModel

from services.pdf_processor import extract_text_from_pdf
from services.text_chunker import chunk_pages
from services.embedding_service import generate_embeddings
from services.vector_store import (
    create_vector_index,
    search_similar_vectors
)


# Create FastAPI application
app = FastAPI(
    title="DocuMind AI",
    description="Intelligent Document Assistant using LLM and RAG",
    version="1.0.0"
)


# Temporary in-memory document storage
document_chunks = []
vector_index = None


# Question request model
class SearchRequest(BaseModel):
    query: str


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


# PDF upload and processing endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    global document_chunks, vector_index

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

        # Divide text into chunks
        chunks = chunk_pages(extracted_pages)

        # Check whether PDF contains extractable text
        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No extractable text found in PDF"
            )

        # Extract text from all chunks
        chunk_texts = [
            chunk["text"] for chunk in chunks
        ]

        # Generate embeddings
        embeddings = generate_embeddings(chunk_texts)

        # Create FAISS index
        index = create_vector_index(embeddings)

        # Store chunks and index
        document_chunks = chunks
        vector_index = index

        # Calculate total characters
        total_text = "\n".join(
            page["text"] for page in extracted_pages
        )

        # Return PDF details
        return {
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "total_characters": len(total_text),
            "total_chunks": len(chunks),
            "embedding_dimension": int(embeddings.shape[1]),
            "message": "PDF processed and indexed successfully",
            "pages": extracted_pages,
            "chunks": chunks
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )


# Search document endpoint
@app.post("/search")
def search_document(
    request: SearchRequest,
    top_k: int = Query(default=3, ge=1, le=10)
):

    # Check whether a PDF has been uploaded
    if vector_index is None or not document_chunks:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF first"
        )

    # Check for empty question
    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # Convert question into an embedding
    query_embedding = generate_embeddings(
        [request.query]
    )[0]

    # Search only as many results as available
    k = min(top_k, len(document_chunks))

    # Search similar vectors
    distances, indices = search_similar_vectors(
        vector_index,
        query_embedding,
        top_k=k
    )

    # Prepare search results
    results = []

    for i, idx in enumerate(indices[0]):

        results.append({
            "chunk_id": document_chunks[idx]["chunk_id"],
            "page_number": document_chunks[idx]["page_number"],
            "text": document_chunks[idx]["text"],
            "distance": float(distances[0][i])
        })

    return {
        "question": request.query,
        "total_results": len(results),
        "results": results
    }

@app.post("/ask")
def ask_question(
    request: SearchRequest,
    top_k: int = Query(default=3, ge=1, le=10)
):
    # Check whether a PDF has been uploaded
    if vector_index is None or not document_chunks:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF first"
        )

    # Check for an empty question
    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # Generate embedding for the question
    query_embedding = generate_embeddings([request.query])[0]

    # Find relevant chunks
    k = min(top_k, len(document_chunks))

    distances, indices = search_similar_vectors(
        vector_index,
        query_embedding,
        top_k=k
    )

    # Prepare context for Gemini
    context = ""

    sources = []

    for i, idx in enumerate(indices[0]):
        chunk = document_chunks[idx]

        context += (
            f"\n[Page {chunk['page_number']}]\n"
            f"{chunk['text']}\n"
        )

        sources.append({
            "chunk_id": chunk["chunk_id"],
            "page_number": chunk["page_number"],
            "distance": float(distances[0][i])
        })

    # Generate answer using Gemini
    answer = generate_answer(
        question=request.query,
        context=context
    )

    return {
        "question": request.query,
        "answer": answer,
        "sources": sources
    }



@app.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...)):

    # Check file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Read uploaded PDF
    file_bytes = await file.read()

    # Validate PDF
    if not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # Check file size (20 MB)
    if len(file_bytes) > 20 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="PDF must be smaller than 20 MB"
        )

    try:
        # Extract text from PDF
        extracted_pages = extract_text_from_pdf(file_bytes)

        if not extracted_pages or not any(
            page["text"].strip() for page in extracted_pages
        ):
            raise HTTPException(
                status_code=400,
                detail="No extractable text found in PDF"
            )

        # Generate document summary
        summary = summarize_document(extracted_pages)

        return {
            "filename": file.filename,
            "total_pages": len(extracted_pages),
            "summary": summary,
            "message": "Document summarized successfully"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Summarization failed: {str(e)}"
        )
