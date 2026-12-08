
from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
import shutil
from pydantic import BaseModel
from services.vector_store import search_chunks

from services.embedding_service import generate_embeddings
from services.vector_store import store_chunks
from services.chat_service import generate_answer


# Initialize FastAPI application
app = FastAPI(
    title="AI Document Chatbot",
    description="Ask questions about your PDF documents",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Upload directory
UPLOAD_DIR = Path("uploads")
class SearchRequest(BaseModel):
    question: str
    top_k: int = 3
UPLOAD_DIR.mkdir(exist_ok=True)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI Document Chatbot!",
        "status": "Backend is running successfully"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "Healthy"
    }


# Upload PDF endpoint
@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    try:
        # Save uploaded PDF
        file_path = UPLOAD_DIR / Path(file.filename).name

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Read PDF
        reader = PdfReader(str(file_path))

        # Initialize chunks
        chunks = []

        chunk_size = 500
        overlap = 100

        # Extract text and create chunks
        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text() or ""

            start = 0

            while start < len(page_text):

                end = start + chunk_size
                chunk_text = page_text[start:end]

                if chunk_text.strip():
                    chunks.append({
                        "page_number": page_number,
                        "text": chunk_text
                    })

                start += chunk_size - overlap

        # Validate extracted text
        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No extractable text found in PDF"
            )

        # Generate embeddings
        chunk_texts = [
            chunk["text"] for chunk in chunks
        ]

        embeddings = generate_embeddings(chunk_texts)

        # Store chunks and embeddings in ChromaDB
        storage_result = store_chunks(
            chunks,
            embeddings,
            file.filename
        )

        # Return response
        return {
            "filename": file.filename,
            "total_pages": len(reader.pages),
            "total_chunks": len(chunks),
            "total_embeddings": len(embeddings),
            "embedding_dimensions": (
                len(embeddings[0]) if embeddings else 0
            ),
            "chunk_size": chunk_size,
            "overlap": overlap,
            "stored_chunks": storage_result["stored_chunks"],
            "document_id": storage_result["document_id"],
            "sample_chunks": [
                {
                    "chunk_number": i + 1,
                    "page_number": chunk["page_number"],
                    "characters": len(chunk["text"])
                }
                for i, chunk in enumerate(chunks[:5])
            ]
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )

    finally:
        await file.close()

@app.post("/search")
def search_documents(request: SearchRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # Generate embedding for the user's question
    question_embeddings = generate_embeddings(
        [request.question]
    )

    query_embedding = question_embeddings[0]

    # Search ChromaDB
    results = search_chunks(
        query_embedding,
        request.top_k
    )

    if not results:
        raise HTTPException(
            status_code=404,
            detail="No documents found. Upload a PDF first."
        )

    return {
        "question": request.question,
        "total_results": len(results),
        "results": results
    }

class ChatRequest(BaseModel):
    question: str
    top_k: int = 3


@app.post("/chat")
def chat_with_documents(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    if request.top_k < 1 or request.top_k > 5:
        raise HTTPException(
            status_code=400,
            detail="top_k must be between 1 and 5"
        )

    # Step 1: Generate question embedding
    question_embeddings = generate_embeddings(
        [request.question]
    )

    query_embedding = question_embeddings[0]

    # Step 2: Search ChromaDB
    results = search_chunks(
        query_embedding,
        request.top_k
    )

    if not results:
        raise HTTPException(
            status_code=404,
            detail="No documents found. Upload a PDF first."
        )

    # Step 3: Prepare document context
    context = "\n\n".join(
        [
            f"Source: {result['filename']}, "
            f"Page: {result['page_number']}\n"
            f"{result['text']}"
            for result in results
        ]
    )

    # Step 4: Generate AI answer
    answer = generate_answer(
        request.question,
        context
    )

    # Step 5: Return answer and sources
    return {
        "question": request.question,
        "answer": answer,
        "sources": [
            {
                "filename": result["filename"],
                "page_number": result["page_number"]
            }
            for result in results
        ]
    }


