from langchain_chroma import Chroma
from app.rag.embeddings import get_embeddings


def create_vectorstore(chunks):

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory="chroma_db",
        collection_name="enterprise_rag"
    )

    return vectordb