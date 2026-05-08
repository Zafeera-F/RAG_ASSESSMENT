from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class DocumentChunk(BaseModel):
    chunk_id: str
    text: str
    document_name: str
    page_number: Optional[int] = None
    chunk_index: int

class Citation(BaseModel):
    document_name: str
    page_number: Optional[int] = None
    text_snippet: str

class RetrievedChunk(BaseModel):
    chunk: DocumentChunk
    score: float

class AskRequest(BaseModel):
    question: str
    debug: bool = False
    top_k: Optional[int] = 5

class AskResponse(BaseModel):
    question: str
    answer: str
    citations: List[Any]
    retrieved_chunks: Optional[List[Any]] = None
    confidence_score: float # Added for Level 2 
    routing_decision: str   # Added to show which model was used 
    timestamp: datetime = datetime.now()
    
class IngestRequest(BaseModel):
    document_path: str
    force_reindex: bool = False

class IngestResponse(BaseModel):
    status: str
    document_name: str
    num_chunks: int
    message: str
    timestamp: datetime = Field(default_factory=datetime.now)