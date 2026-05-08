import re
import fitz  # PyMuPDF
from pathlib import Path
from typing import List, Tuple
from src.models import DocumentChunk

class PDFProcessor:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def load_pdf(self, pdf_path: str) -> List[Tuple[int, str]]:
        pdf_path = Path(pdf_path)
        pages = []
        with fitz.open(pdf_path) as doc:
            for page_num in range(len(doc)):
                page = doc[page_num]
                text = page.get_text("text")
                text = self._clean_text(text)
                if text.strip():
                    pages.append((page_num + 1, text))
        return pages

    def _clean_text(self, text: str) -> str:
        text = re.sub(r'-\n', '', text) 
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def chunk_pages(self, pages: List[Tuple[int, str]], document_name: str) -> List[DocumentChunk]:
        chunks = []
        chunk_counter = 0
        for page_num, page_text in pages:
            start = 0
            while start < len(page_text):
                end = start + self.chunk_size
                chunk_content = page_text[start:end]
                chunks.append(DocumentChunk(
                    chunk_id=f"{document_name}_p{page_num}_c{chunk_counter}",
                    text=chunk_content,
                    document_name=document_name,
                    page_number=page_num,
                    chunk_index=chunk_counter
                ))
                chunk_counter += 1
                if end >= len(page_text): break
                start += (self.chunk_size - self.chunk_overlap)
        return chunks

    def process_document(self, pdf_path: str) -> List[DocumentChunk]:
        document_name = Path(pdf_path).stem
        pages = self.load_pdf(pdf_path)
        return self.chunk_pages(pages, document_name)