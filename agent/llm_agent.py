from agent.constants import USER, ASSISTANT
from agent.enums import ToolType
from agent.memory import ConversationMemory
from agent.rag import answer_with_context
from agent.router import choose_tool
from agent.tools import calculator_tool


def run_agent(query, db, router_llm, chat_llm, memory : ConversationMemory):
    tool = choose_tool(query, router_llm)
    print(f"Tool chosen by agent - {tool}")
    answer = ""
    if tool==ToolType.CALCULATOR:
        answer = calculator_tool(query)
    else:
        answer = answer_with_context(chat_llm, db, query, memory)
    memory.add_message(USER, query)
    memory.add_message(ASSISTANT, answer)
    return answer