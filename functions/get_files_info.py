import os
from typing import Any
from openai.types.chat import ChatCompletionToolParam

def get_files_info(working_directory: str, directory: str = ".") -> str:
    Absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(Absolute_path, directory))

    valid_target_dir = os.path.commonpath([Absolute_path, target_dir]) == Absolute_path
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    items = os.listdir(target_dir)
    item_info = {}
    lines = []
    
    try:
        for item in items:
            item_path = os.path.join(target_dir, item)
    
            item_info[item] = {
                "file_size": os.path.getsize(item_path),
                "is_dir": os.path.isdir(item_path)
            }

        for name, details in item_info.items():
            lines.append(f"- {name}: file_size={details['file_size']} bytes, is_dir={details['is_dir']}")
        return "\n".join(lines)
    except OSError as e:
        return f"Error: {e}"
    
schema_get_files_info: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
