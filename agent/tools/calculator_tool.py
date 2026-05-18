from agent.constants import EXPRESSION

def calculator_tool(arguments):
    expression = arguments.get(EXPRESSION)
    try:
        result = eval(expression)
        return f"result: {result}"
    except Exception:
        return "invalid math expression"