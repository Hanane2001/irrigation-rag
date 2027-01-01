from fastapi import FastAPI
from app.core.config import settings
from app.modules.query.router import router as query_router

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG,)

@app.get("/")
def root():
    return {
        "message": "Welcome to Irrigation RAG Assistant",
        "status": "running",
    }

app.include_router(query_router)