import json
from src.rag_pipeline import RAGPipeline

def run_eval():
    pipeline = RAGPipeline()
    with open("evaluation/questions.json", "r") as f:
        questions = json.load(f)
    
    results = []
    for q in questions:
        resp = pipeline.ask(q["question"])
        results.append({
            "id": q["id"],
            "question": q["question"],
            "answer": resp.answer,
            "has_citations": len(resp.citations) > 0
        })
        print(f"Evaluated Q{q['id']}")

    with open("evaluation/results.json", "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    run_eval()