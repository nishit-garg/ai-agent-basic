from agent.constants import DESCRIPTION
from agent.enums import ToolType
from agent.tools_registry import TOOLS

def choose_tool(query, router_llm):
    prompt = f"""
    You are an AI router.
    
    Available Tools:
    
    1. calculator
    Description: {TOOLS[ToolType.CALCULATOR][DESCRIPTION]}
    
    2. rag
    Description: {TOOLS[ToolType.RAG][DESCRIPTION]}
    
    User Query:
    {query}
    
    Return Only 1 word:
    - calculator
    - rag
    """

    response = router_llm(prompt).strip()
    print(f"\n[Router response: {response}]")
    if response==ToolType.CALCULATOR.value:
        return ToolType.CALCULATOR

    return ToolType.RAG