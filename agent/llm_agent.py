from agent.constants import USER, ASSISTANT, FUNCTION
from agent.enums import ToolType
from agent.memory import ConversationMemory
from agent.rag import answer_with_context
from agent.router import choose_tool
from agent.tools_registry import TOOLS

def run_agent(query, db, router_llm, chat_llm, memory : ConversationMemory):
    tool = choose_tool(query, router_llm)
    print(f"Tool chosen by agent - {tool}")
    memory.add_message(USER, query)
    if tool == ToolType.RAG:
        answer = answer_with_context(chat_llm, db, query, memory)
    else:
        tool_function = TOOLS[tool][FUNCTION]
        answer = tool_function(query)

    memory.add_message(ASSISTANT, answer)
    return answer