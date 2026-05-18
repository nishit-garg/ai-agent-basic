from agent.constants import DESCRIPTION, PARAMETERS
from agent.router_response_parser import parse_router_response
from agent.tools_registry import TOOLS

def build_tools_prompt():
    tools_text = []
    for index, (tool_type, metadata) in enumerate(TOOLS.items(), start=1):
        tool_info = f"""
        {index}. {tool_type.value}
        Description: {metadata[DESCRIPTION]}
        Parameters: {metadata[PARAMETERS]}
        """
        tools_text.append(tool_info)
        return "\n".join(tools_text)


def choose_tool(query, router_llm):
    available_tools = build_tools_prompt()
    prompt = f"""
    You are an AI router.

    Available Tools:
    {available_tools}

    User Query:
    {query}

    Return ONLY valid JSON.
    
    Examples:
    
    {{
        "tool": "calculator".
        "arguments":{{
            "expression": "98932*453"
        }}
    }}
    
    {{
        "tool": "file_reader",
        "arguments":{{
            "file_name": "sample.txt"
        }}
    }}
    
    {{
        "tool": "time",
        "arguments":{{}}
    }}
    
    """

    response = router_llm(prompt)
    print(f"\n[Router response: {response}]")

    parsed_response = parse_router_response(response)

    return parsed_response