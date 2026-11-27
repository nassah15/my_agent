import os
from config import MAX_CHARS
from openai.types.chat import ChatCompletionToolParam

def get_file_content(working_directory: str, file_path: str) -> str:
    Absolute_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(Absolute_path, file_path))

    valid_target_path = os.path.commonpath([Absolute_path, target_path]) == Absolute_path
    if not valid_target_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(target_path, "r") as f:
            content = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content            
    except OSError as e:
        return f"Error: {e}"
    
schema_get_file_content: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns the contents of a file given its path relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string"
                },
            },
        },
    },
}

    