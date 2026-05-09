import os


def read_file(query):
    words = query.split()
    file_name = words[-1]
    file_path = os.path.join("data", file_name)
    if not os.path.exists(file_path):
        return "File Does NOT Exist"

    try:
        with open(file_path, "r") as file: #automatically closes file
            context = file.read()
            return context
    except Exception as e:
        return f"Error reading file: {str(e)}"