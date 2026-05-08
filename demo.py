#!/usr/bin/env python3
"""
Quick demo script for Aviation RAG Chat.

Tests the system with sample questions.
"""
from src.rag_pipeline import RAGPipeline
from src.config import settings


def main():
    print("="*60)
    print("Aviation RAG Chat - Quick Demo")
    print("="*60)
    
    # Initialize pipeline
    print("\nInitializing system...")
    pipeline = RAGPipeline()
    
    # Check status
    stats = pipeline.get_stats()
    print(f"\n📊 System Status:")
    print(f"  - Documents indexed: {len(stats.get('documents', []))}")
    print(f"  - Total chunks: {stats.get('num_chunks', 0)}")
    
    if stats.get('num_chunks', 0) == 0:
        print("\n⚠️  No documents indexed!")
        print("Please ingest a document first:")
        print("  python ingest.py data/your_document.pdf")
        return
    
    # Sample questions
    questions = [
        "What is ergonomics in aviation instrumentation?",
        "What is parallax error?",
        "What is a logarithmic scale instrument?",
    ]
    
    print(f"\n🤔 Testing with {len(questions)} questions...\n")
    
    for i, question in enumerate(questions, 1):
        print(f"\n{'='*60}")
        print(f"Question {i}: {question}")
        print(f"{'='*60}")
        
        try:
            response = pipeline.ask(question, debug=False)
            
            print(f"\n✓ Answer:")
            print(f"  {response.answer}\n")
            
            if response.citations:
                print(f"📚 Citations ({len(response.citations)}):")
                for j, citation in enumerate(response.citations, 1):
                    page_info = f"page {citation.page_number}" if citation.page_number else "unknown page"
                    print(f"  [{j}] {citation.document_name}, {page_info}")
                    print(f"      \"{citation.text_snippet[:80]}...\"")
            else:
                print("📚 No citations (information not available)")
        
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    print(f"\n{'='*60}")
    print("Demo complete!")
    print(f"{'='*60}\n")
    
    print("💡 Tips:")
    print("  - Try more questions using the API: python -m uvicorn src.api:app")
    print("  - Run full evaluation: python evaluate.py")
    print("  - Check API docs at: http://localhost:8000/docs")


if __name__ == "__main__":
    main()