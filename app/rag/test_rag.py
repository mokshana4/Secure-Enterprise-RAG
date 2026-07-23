from dotenv import load_dotenv

load_dotenv()

from app.rag.rag_chain import ask_question

question = input("Ask a question: ")

answer, docs = ask_question(question)

print("\n===== ANSWER =====\n")
print(answer)

print("\n===== SOURCES =====\n")

for i, doc in enumerate(docs, start=1):
    print(f"Source {i}")
    print("-" * 50)
    print(doc.page_content[:300])
    print("\n")