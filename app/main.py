from fastapi import FastAPI

from app.api.chat import router as chat_router

from app.api.upload import router as upload_router

from app.api.auth import router as auth_router

from app.api.audit import router as audit_router

from app.api.history import router as history_router

app = FastAPI(
    title="Enterprise RAG"
)

app.include_router(chat_router)

app.include_router(upload_router)

app.include_router(auth_router)

app.include_router(audit_router)

app.include_router(history_router)


@app.get("/")
def home():
    return {
        "message": "Enterprise RAG Running"
    }