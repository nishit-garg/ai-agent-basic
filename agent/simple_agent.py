from agent.tools.calculator_tool import calculator_tool


def decide_and_answer(query, rag_func, db, llm_func):
    query_lower = query.lower()

    #Decision1 : Math
    if any(char.isdigit() for char in query):
        if any(op in query for op in ["+", "-", "*", "/"]):
            return calculator_tool(query)

    #Decision2: RAG
    return rag_func(llm_func, db, query)