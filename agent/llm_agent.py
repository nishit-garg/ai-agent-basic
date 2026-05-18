from agent.constants import USER, ARGUMENTS, FUNCTION, TOOL, ASSISTANT
from agent.enums import ToolType
from agent.memory import ConversationMemory
from agent.rag import answer_with_context
from agent.routers.structured_router import choose_tool
from agent.tools_registry import TOOLS

def run_agent(query, db, router_llm, chat_llm, memory : ConversationMemory):
    router_response = choose_tool(query, router_llm)
    tool_name = router_response[TOOL]
    arguments = router_response[ARGUMENTS]
    print(f"Tool chosen by agent - {tool_name}")
    print(f"Tool Arguments - {arguments}")
    memory.add_message(USER, query)
    if tool_name == ToolType.RAG.value:
        answer = answer_with_context(chat_llm, db, query, memory)
    else:
        tool_type = ToolType(tool_name)
        tool_function = TOOLS[tool_type][FUNCTION]
        answer = tool_function(arguments)

    memory.add_message(ASSISTANT, answer)
    return answer