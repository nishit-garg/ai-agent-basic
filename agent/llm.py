import os

from dotenv import load_dotenv
from openai import OpenAI
from agent.constants import MODEL_NAME, ROLE, USER

load_dotenv(verbose=True)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def router_llm(prompt:str):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{ROLE: USER, "content": prompt}],
    )
    return response.choices[0].message.content


def chat_llm(messages) -> str:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )
    #print(response)
    usage = response.usage
    print(f"Prompt Tokens : {usage.prompt_tokens}")
    print(f"Output Tokens : {usage.completion_tokens}")
    return response.choices[0].message.content