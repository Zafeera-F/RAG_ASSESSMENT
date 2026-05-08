import requests
from src.config import settings

class LLMProvider:
    def __init__(self):
        self.url = f"{settings.ollama_base_url}/api/generate"
        self.strong_model = "llama3" # High reasoning [cite: 110]
        self.fast_model = "tinyllama" # Fast/Cheap [cite: 109]

    def route_query(self, question: str) -> str:
        """Determines if a query is simple or complex."""
        if len(question.split()) < 8:
            return self.fast_model
        return self.strong_model

    def generate_answer(self, question: str, chunks: list, model: str):
        if not chunks:
            return "This information is not available in the provided document(s).", []

        context = "\n".join([f"Page {c.page_number}: {c.text}" for c in chunks])
        prompt = f"Using context, answer the question. Context:\n{context}\n\nQuestion: {question}"

        response = requests.post(self.url, json={
            "model": model, 
            "prompt": prompt, 
            "stream": False, 
            "options": {"temperature": 0.0}
        })
        return response.json().get("response", "").strip()