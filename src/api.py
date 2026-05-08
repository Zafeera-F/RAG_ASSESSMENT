from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from src.rag_pipeline import RAGPipeline
from src.models import AskRequest, AskResponse, IngestRequest, IngestResponse

# Initialize the FastAPI application [cite: 22, 79]
app = FastAPI(
    title="AIRMAN Aviation RAG API",
    description="Level 2 RAG System with Query Routing and Confidence Thresholding",
    version="2.0.0"
)

# Initialize the RAG Pipeline [cite: 88]
# This loads the Vector Store, Embedding Model, and LLM Provider
rag = RAGPipeline()

# Configure CORS (Cross-Origin Resource Sharing) 
# Mandatory to allow the frontend (index.html) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["Root"])
async def root():
    """Welcome endpoint."""
    return {
        "message": "Aviation RAG API is online",
        "level": 2,
        "features": ["Query Routing", "Confidence Thresholding", "Strict Grounding"]
    }

@app.get("/health", tags=["System"])
async def health():
    """
    Health check endpoint (Level 1 Requirement D)[cite: 85].
    Returns the number of indexed chunks to verify ingestion success.
    """
    try:
        stats = rag.get_stats()
        return {
            "status": "healthy",
            "chunks_indexed": stats.get("num_chunks", 0),
            "documents": stats.get("documents", [])
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"System unhealthy: {str(e)}"
        )

@app.post("/ingest", response_model=IngestResponse, tags=["Ingestion"])
async def ingest(req: IngestRequest):
    """
    Ingest a PDF document (Level 1 Requirement A)[cite: 80].
    Extracts text, creates overlapping chunks, and stores embeddings.
    """
    try:
        response = rag.ingest_document(req.document_path, req.force_reindex)
        return response
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="PDF file not found at the provided path.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask", response_model=AskResponse, tags=["Query"])
async def ask(req: AskRequest):
    """
    Ask a question (Level 1 Requirement B + Level 2 Routing)[cite: 81].
    
    Level 2 Features implemented in this endpoint:
    1. Confidence Thresholding: Refuses if retrieval quality is low[cite: 111].
    2. Model Routing: Routes query to appropriate LLM[cite: 109, 110].
    """
    try:
        # Validate input
        if not req.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty.")
            
        # Execute RAG flow
        return rag.ask(req.question, req.debug)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    # Standard port 8000 as per technical requirements [cite: 78]
    uvicorn.run(app, host="0.0.0.0", port=8000)