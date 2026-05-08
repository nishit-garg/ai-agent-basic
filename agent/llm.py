import os

from dotenv import load_dotenv
from openai import OpenAI

from agent.constants import MODEL_NAME

load_dotenv(verbose=True)
def get_llm_response(prompt: str) -> str:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role":"user", "content":prompt}]
    )
    print(response)
    usage = response.usage
    print(f"Prompt Tokens : {usage.prompt_tokens}")
    print(f"Output Tokens : {usage.completion_tokens}")
    return response.choices[0].message.content