from fastapi import FastAPI , Query
from app.rag.engine import RAGEngine

app = FastAPI()

rag_engine = RAGEngine()

@app.get("/ask")
async def ask_question(query: str=Query(..., description="The question to ask the RAG engine.")):
    """Endpoint to ask a question and get an answer from the RAG engine."""
    try:
        answer = rag_engine.generate_answer(query)
        return {"query": query, "answer": answer}
    except Exception as e:
        return {
            "query": query,
            "answer": None,
            "error": str(e)}