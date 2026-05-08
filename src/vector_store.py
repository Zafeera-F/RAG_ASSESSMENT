import pickle
import faiss
import numpy as np
from pathlib import Path
from typing import List
from sentence_transformers import SentenceTransformer
from src.models import DocumentChunk, RetrievedChunk

class VectorStore:
    def __init__(self, embedding_model_name: str, store_path: Path):
        self.model = SentenceTransformer(embedding_model_name)
        self.store_path = store_path
        self.dimension = self.model.get_sentence_embedding_dimension()
        self.index = faiss.IndexFlatL2(self.dimension)
        self.chunks: List[DocumentChunk] = []
        self._load()

    def add_chunks(self, chunks: List[DocumentChunk]):
        if not chunks: return
        embeddings = self.model.encode([c.text for c in chunks])
        self.index.add(np.array(embeddings).astype('float32'))
        self.chunks.extend(chunks)
        self._save()

    def search(self, query: str, top_k: int = 5) -> List[RetrievedChunk]:
        if self.index.ntotal == 0: return []
        query_emb = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_emb).astype('float32'), top_k)
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < len(self.chunks):
                results.append(RetrievedChunk(chunk=self.chunks[idx], score=float(dist)))
        return results

    def get_stats(self) -> dict:
        """Required for ingestion check and API health."""
        return {
            "num_chunks": len(self.chunks),
            "documents": list(set(chunk.document_name for chunk in self.chunks))
        }

    def _save(self):
        self.store_path.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(self.store_path / "faiss.index"))
        with open(self.store_path / "chunks.pkl", "wb") as f:
            pickle.dump(self.chunks, f)

    def _load(self):
        if (self.store_path / "faiss.index").exists():
            self.index = faiss.read_index(str(self.store_path / "faiss.index"))
            with open(self.store_path / "chunks.pkl", "rb") as f:
                self.chunks = pickle.load(f)

    def clear(self):
        self.index = faiss.IndexFlatL2(self.dimension)
        self.chunks = []
        for f in self.store_path.glob("*"): f.unlink()