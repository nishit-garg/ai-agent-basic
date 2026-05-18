from agent.constants import DESCRIPTION
from agent.enums import ToolType
from agent.tools_registry import TOOLS

def build_tools_prompt():
    tools_text = []
    for index, (tool_type, metadata) in enumerate(TOOLS.items(), start=1):
        tool_info = f"""
        {index}. {tool_type.value}
        Description: {metadata[DESCRIPTION]}
        """
        tools_text.append(tool_info)
        return "\n".join(tools_text)

def build_tool_names():
    return "\nOR\n".join(
        [tool.value for tool in TOOLS.keys()]
    )

def choose_tool(query, router_llm):
    available_tools = build_tools_prompt()
    valid_tool_names = build_tool_names()
    prompt = f"""
    You are an AI router.
    
    Available Tools:
    {available_tools}
    
    User Query:
    {query}
    
    Return Only 1 tool name:
    {valid_tool_names}
    """

    response = router_llm(prompt).strip()
    print(f"\n[Router response: {response}]")

    for tool in TOOLS.keys():
        if response == tool.value:
            return tool

    return ToolType.RAG