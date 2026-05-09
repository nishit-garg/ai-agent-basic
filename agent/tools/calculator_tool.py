def calculator_tool(query:str):
    try:
        result = eval(query)
        return f"result: {result}"
    except Exception:
        return "invalid math expression"