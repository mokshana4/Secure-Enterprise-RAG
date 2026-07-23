from app.llm import get_llm

from app.rag.department_retriever import get_department_retriever

def ask_question(question, role):

    retriever = get_department_retriever(role)

    docs = retriever.invoke(question)
    print("Retrieved Docs:", len(docs))
    print(context[:1000])

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are an enterprise document assistant.

Answer the question ONLY using the provided context.

Context:
{context}

Question:
{question}

If relevant information exists in the context, provide a concise answer.

Only if the context is completely unrelated to the question, respond:
"I could not find this information in the documents."

Answer:
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content, docs

