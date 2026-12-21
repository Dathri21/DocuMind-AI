
from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.documents import router as documents_router
from app.api.chat import router as chat_router
from app.api.summaries import router as summaries_router
from app.api.comparison import router as comparison_router
from app.api.extraction import router as extraction_router
from app.api.conversations import router as conversations_router
from app.api.evaluation import router as evaluation_router
from app.api.hallucination import router as hallucination_router
from app.api.auth import router as auth_router
app = FastAPI(
    title="DocuMind AI",
    description="Advanced AI Document Analysis and Retrieval Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind AI",
        "status": "running"
    }


app.include_router(health_router)
app.include_router(documents_router)
app.include_router(chat_router)
app.include_router(summaries_router)
app.include_router(comparison_router)
app.include_router(extraction_router)
app.include_router(conversations_router)
app.include_router(evaluation_router)
app.include_router(hallucination_router)
app.include_router(auth_router)