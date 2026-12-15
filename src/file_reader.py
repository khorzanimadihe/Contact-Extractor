import os

def open_file(file_path):
    if not file_path.strip():
        print("File name cannot be empty")
        return None
    try:
        if os.path.exists(file_path):
            path = file_path
        else:
            path = os.path.join("data", file_path)
        with open(path, "r") as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print("this file doesn't exists.")
        return None