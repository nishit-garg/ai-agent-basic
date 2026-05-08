from agent.enums import ToolType
from agent.rag import answer_with_context
from agent.router import choose_tool
from agent.tools import calculator_tool


def run_agent(query, db, llm_func):
    tool = choose_tool(query, llm_func)
    print(f"Tool chosen by agent - {tool}")

    if tool==ToolType.CALCULATOR:
        return calculator_tool(query)

    return answer_with_context(llm_func, db, query)