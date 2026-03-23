from fastapi import FastAPI
from rag_services import get_rag_response

app = FastAPI()

@app.get("/")
def home():
    return {"message": "RAG System Running"}

@app.post("/ask")
def ask(question: str):

    answer = get_rag_response(question)

    return {
        "question": question,
        "answer": answer
    }