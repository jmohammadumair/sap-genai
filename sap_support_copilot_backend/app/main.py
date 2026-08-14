from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="SAP AI Support Engineer")

# Enable CORS for local UI5 development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SupportRequest(BaseModel):
    question: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/api/support")
def support(request: SupportRequest):
    return {
        "answer": f"Received SAP problem: {request.question}"
    }
    
@app.get("/")
def rooot():
    return {"message": "Welcome to the SAP AI Support Engineer API!"}