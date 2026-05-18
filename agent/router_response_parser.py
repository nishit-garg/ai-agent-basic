import json

from agent.constants import TOOL, RAG, ARGUMENTS

def clean_json_response(response: str):
    response = response.strip()
    response = response.replace("```json","")
    response = response.replace("```","")
    return response.strip()

def parse_router_response(response: str):
    try:
        cleaned_json = clean_json_response(response)
        parsed_response = json.loads(cleaned_json)
        return parsed_response
    except Exception:
        return {
            TOOL: RAG,
            ARGUMENTS: {}
        }