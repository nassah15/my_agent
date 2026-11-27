import os
from openai.types.chat import ChatCompletionToolParam

def write_file(working_directory: str, file_path: str, content: str) -> str:
    Absolute_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(Absolute_path, file_path))
    valid_target_path = os.path.commonpath([Absolute_path, target_path]) == Absolute_path

    if not valid_target_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    parent_dir = os.path.dirname(target_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
    
    try:
        with open(target_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{target_path}" ({len(content)} characters written)'
    except OSError as e:
        return f"Error: {e}"
    
schema_write_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes the provided text to a file at a path relative to the working directory, creating the file if needed or overwriting it if it exists",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string"},
                "content": {"type": "string"}
            },
        },
    },
}
