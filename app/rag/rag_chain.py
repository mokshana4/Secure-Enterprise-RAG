from app.llm import get_llm

from app.rag.department_retriever import get_department_retriever

# def ask_question(question, role):

#     retriever = get_department_retriever(role)

#     docs = retriever.invoke(question)
#     print("Retrieved Docs:", len(docs))

#     context = "\n\n".join(
#         [doc.page_content for doc in docs]
#     )

#     print(context[:1000])

def ask_question(question, role):

    retriever = get_department_retriever(role)

    docs = retriever.invoke(question)

    print("=" * 60)
    print("Retrieved Docs:", len(docs))

    for i, doc in enumerate(docs):
        print(f"\nDocument {i+1}")
        print(doc.page_content[:500])

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    print(context[:1000])

    prompt = f"""
You are an enterprise document assistant.

Answer ONLY using the provided context.

Context:
{context}

Question:
{question}

Instructions:
- Give a detailed and comprehensive answer.
- Write at least 3 well-structured paragraphs whenever enough information exists.
- Explain concepts instead of just listing them.
- Include important details, workflows, components, and relationships.
- Use bullet points where appropriate.
- Do not invent information that is not present in the context.
- If the answer cannot be found in the context, respond only:
"I could not find this information in the documents."

Answer:
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content, docs

