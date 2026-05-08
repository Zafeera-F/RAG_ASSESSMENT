#!/usr/bin/env python3
"""
Standalone script for ingesting aviation PDF documents.

Usage:
    python ingest.py <pdf_path> [--force]
    
Example:
    python ingest.py data/aviation_manual.pdf
    python ingest.py data/aviation_manual.pdf --force
"""
import sys
import argparse
from pathlib import Path
from src.rag_pipeline import RAGPipeline


def main():
    parser = argparse.ArgumentParser(
        description="Ingest aviation PDF documents into the RAG system"
    )
    parser.add_argument(
        "pdf_path",
        type=str,
        help="Path to the PDF document to ingest"
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force reindexing if document already exists"
    )
    
    args = parser.parse_args()
    
    # Validate file exists
    pdf_path = Path(args.pdf_path)
    if not pdf_path.exists():
        print(f"Error: File not found: {pdf_path}")
        sys.exit(1)
    
    if not pdf_path.suffix.lower() == '.pdf':
        print(f"Error: File must be a PDF: {pdf_path}")
        sys.exit(1)
    
    # Initialize pipeline
    print("Initializing RAG pipeline...")
    pipeline = RAGPipeline()
    
    # Ingest document
    try:
        response = pipeline.ingest_document(
            document_path=str(pdf_path),
            force_reindex=args.force
        )
        
        print(f"\n{'='*60}")
        print(f"Status: {response.status}")
        print(f"Document: {response.document_name}")
        print(f"Chunks: {response.num_chunks}")
        print(f"Message: {response.message}")
        print(f"{'='*60}\n")
        
        if response.status == "success":
            print("✓ Document successfully ingested!")
        elif response.status == "skipped":
            print("⊘ Document already indexed. Use --force to reindex.")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()