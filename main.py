from agent.llm import get_llm_response
from agent.llm_agent import run_agent
from agent.rag import answer_with_context
from agent.retriever import create_vector_store
from agent.simple_agent import decide_and_answer


def main1():
    response = get_llm_response("Explain AI Agent in 1 line only.")
    print(response)

def main2():
    db = create_vector_store()

    while True:
        query = input("Ask a question: ")
        answer = answer_with_context(get_llm_response, db, query)
        print(f"answer = {answer}")

def main3():
    db = create_vector_store()
    while True:
        query = input("Ask a question: ")
        answer = decide_and_answer(query, answer_with_context, db, get_llm_response)
        print(f"answer = {answer}")

def main4():
    db = create_vector_store()
    while True:
        query = input("Ask a question: ")
        answer = run_agent(query, db, get_llm_response)
        print(f"answer = {answer}")

if __name__ == "__main__":
    #main1()
    #main2()
    #main3()
    main4()