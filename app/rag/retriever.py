from langchain_chroma import Chroma
from app.rag.embeddings import get_embeddings


def get_retriever():

    vectordb = Chroma(
        persist_directory="chroma_db",
        embedding_function=get_embeddings(),
        collection_name="enterprise_rag"
    )

    return vectordb.as_retriever(
        search_kwargs={"k": 3}
    )