from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.rag.rag_chain import ask_question

from app.auth.dependencies import get_current_user

from app.utils.logger import (
    log_action,
    save_chat
)

from app.security.guardrails import check_prompt_injection
from app.security.pii import redact_pii

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(
    request: ChatRequest,
    user: dict = Depends(get_current_user)
):

    print(user)

    # Prompt Injection Guardrail
    if not check_prompt_injection(request.question):

        log_action(
            user["username"],
            user["role"],
            "BLOCKED_QUERY",
            request.question
        )

        return {
            "error": "Blocked by security guardrail"
        }

    # PII Redaction
    clean_question = redact_pii(
        request.question
    )

    # If PII detected, return redacted version immediately
    if clean_question != request.question:

        log_action(
            user["username"],
            user["role"],
            "PII_DETECTED",
            clean_question
        )

        return {
            "answer": clean_question
        }

    # Normal RAG Flow
    answer, docs = ask_question(
        clean_question,
        user["role"]
    )

    # Redact PII from answer
    answer = redact_pii(answer)

    save_chat(
        user["username"],
        user["role"],
        request.question,
        answer
    )

    # Audit Log
    log_action(
        user["username"],
        user["role"],
        "CHAT",
        request.question
    )

    return {
        "answer": answer,
        "sources": [
            {
                "page": doc.metadata.get("page", "N/A"),
                "content": redact_pii(
                    doc.page_content[:300]
                )
            }
            for doc in docs
        ]
    }