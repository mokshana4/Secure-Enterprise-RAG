from dotenv import load_dotenv

load_dotenv()

from app.rag.loader import load_pdf
from app.rag.splitter import split_documents
from app.rag.vectorstore import create_vectorstore


pdf_path = "documents/rag-file.pdf"

documents = load_pdf(pdf_path)

chunks = split_documents(documents)

create_vectorstore(chunks)

print("Ingestion Completed")