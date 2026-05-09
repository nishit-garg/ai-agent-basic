from langchain_community.vectorstores import FAISS


def answer_with_context(llm_func, db:FAISS, query, memory):
    docs = db.similarity_search(query)
    context = "\n".join([doc.page_content for doc in docs])

    #print(f"Context is {context}")

    prompt = f"""
    Answer the question only on the basis of the context below
    context: {context}
    Question: {query}
    """

    messages = memory.get_history().copy()
    messages.append({
        "role": "user",
        "content": prompt
    })

    return llm_func(messages)