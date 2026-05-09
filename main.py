from agent.constants import USER, ASSISTANT
from agent.llm import  router_llm, chat_llm
from agent.llm_agent import run_agent
from agent.memory import ConversationMemory
from agent.retriever import create_vector_store


def main():
    db = create_vector_store()
    memory = ConversationMemory()
    while True:
        query = input("Ask a question: ")
        answer = run_agent(query, db, router_llm, chat_llm, memory)
        print(f"########answer = {answer}")


if __name__ == "__main__":
    main()