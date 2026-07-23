from langchain_chroma import Chroma
from app.rag.embeddings import get_embeddings

def get_department_retriever(role):

    vectordb = Chroma(
        persist_directory="chroma_db",
        embedding_function=get_embeddings(),
        collection_name="enterprise_rag"
    )

    if role == "Admin":
        return vectordb.as_retriever(
            search_kwargs={"k": 3}
        )

    return vectordb.as_retriever(
        search_kwargs={
            "k": 3,
            "filter": {
                "department": role
            }
        }
    )