import os

from agent.constants import FILE_NAME


def read_file(arguments):
    file_name = arguments.get(FILE_NAME)
    if not file_name:
        return "Please provide a file name"
    file_path = os.path.join("data", file_name)
    if not os.path.exists(file_path):
        return "File Does NOT Exist"

    try:
        with open(file_path, "r", encoding="utf-8") as file: #automatically closes file
            context = file.read()
            return context
    except Exception as e:
        return f"Error reading file: {str(e)}"