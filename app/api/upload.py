from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.rag.loader import load_pdf
from app.rag.splitter import split_documents
from app.rag.vectorstore import create_vectorstore

from fastapi import Depends
from app.auth.dependencies import get_current_user

from app.auth.rbac import require_role

from fastapi import Form

from app.utils.logger import log_action

router = APIRouter()

UPLOAD_DIR = "documents"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")

async def upload_pdf(
    file: UploadFile = File(...),
    department: str = Form(...),
    user: dict = Depends(get_current_user)
):
    
    if user["role"] != "Admin":

        return {
            "error":
            "Only Admin can upload documents"
        }

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    documents = load_pdf(file_path)

    chunks = split_documents(documents)

    for chunk in chunks:
        chunk.metadata["department"] = department
        chunk.metadata["uploaded_by"] = user["username"]

    create_vectorstore(chunks)

    log_action(
        user["username"],
        user["role"],
        "UPLOAD",
        file.filename
    )

    return {
        "message": f"{file.filename} uploaded successfully"
    }

    print(f"Uploaded File: {file.filename}")
    print(chunks[0].metadata)