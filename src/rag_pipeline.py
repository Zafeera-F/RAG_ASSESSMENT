from pathlib import Path
from typing import List, Optional
from src.pdf_processor import PDFProcessor
from src.vector_store import VectorStore
from src.llm_provider import LLMProvider
from src.models import AskResponse, IngestResponse, DocumentChunk, RetrievedChunk
from src.config import settings

class RAGPipeline:
    def __init__(self):
        """Initializes components for Level 1 + Level 2 logic."""
        self.pdf_processor = PDFProcessor(
            chunk_size=settings.chunk_size, 
            chunk_overlap=settings.chunk_overlap
        )
        self.vector_store = VectorStore(
            embedding_model_name=settings.embedding_model,
            store_path=settings.vector_store_path
        )
        self.llm_provider = LLMProvider()
        
        # Level 2 Threshold: Similarity score below this will trigger refusal [cite: 111]
        self.confidence_threshold = 0.4 

    def ingest_document(self, document_path: str, force_reindex: bool = False) -> IngestResponse:
        """Standard ingestion pipeline (Level 1 Requirement A) [cite: 30-38]."""
        doc_path = Path(document_path)
        doc_name = doc_path.stem
        
        stats = self.vector_store.get_stats()
        if doc_name in stats["documents"] and not force_reindex:
            return IngestResponse(
                status="skipped",
                document_name=doc_name,
                num_chunks=0,
                message="Document already indexed."
            )

        chunks = self.pdf_processor.process_document(document_path)
        self.vector_store.add_chunks(chunks)
        
        return IngestResponse(
            status="success",
            document_name=doc_name,
            num_chunks=len(chunks),
            message=f"Successfully indexed {len(chunks)} chunks."
        )

    def ask(self, question: str, debug: bool = False) -> AskResponse:
        """
        Modified ask flow with Level 2 Routing and Confidence Thresholding[cite: 108].
        """
        # 1. Retrieval stage [cite: 42-43]
        retrieved_results = self.vector_store.search(question, top_k=settings.top_k)
        
        # 2. Level 2: Calculate Confidence 
        # We use the similarity score of the top-ranked chunk
        top_confidence = retrieved_results[0].score if retrieved_results else 0.0
        
        # 3. Level 2: Confidence Thresholding 
        if top_confidence < self.confidence_threshold:
            return AskResponse(
                question=question,
                answer="This information is not available in the provided document(s). (Reason: Low retrieval confidence)",
                citations=[],
                retrieved_chunks=retrieved_results if debug else None,
                confidence_score=top_confidence,
                routing_decision="refused_low_confidence"
            )

        # 4. Level 2: Query Routing [cite: 109, 110, 114]
        # Route based on question length or complexity
        selected_model = self.llm_provider.route_query(question)
        
        # 5. Generation stage with strict grounding [cite: 53-57]
        chunks = [r.chunk for r in retrieved_results]
        answer, citations = self.llm_provider.generate_answer(
            question=question, 
            chunks=chunks,
            model_name=selected_model
        )
        
        return AskResponse(
            question=question,
            answer=answer,
            citations=citations,
            retrieved_chunks=retrieved_results if debug else None,
            confidence_score=top_confidence,
            routing_decision=f"routed_to_{selected_model}"
        )

    def get_stats(self):
        """Returns current system indexing statistics[cite: 85]."""
        return self.vector_store.get_stats()