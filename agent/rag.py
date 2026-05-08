from langchain_community.vectorstores import FAISS


def answer_with_context(llm_func, db:FAISS, query):
    docs = db.similarity_search(query)
    context = "\n".join([doc.page_content for doc in docs])

    print(f"Context is {context}")

    prompt = f"""
    Answer the question only on the basis of the context below
    context: {context}
    Question: {query}
    """

    return llm_func(prompt)