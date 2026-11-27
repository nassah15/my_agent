import os
import subprocess
from openai.types.chat import ChatCompletionToolParam

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    Absolute_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(Absolute_path, file_path))
    valid_target_path = os.path.commonpath([Absolute_path, target_path]) == Absolute_path

    if not valid_target_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if not target_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_path]

    try:
        if args:
            command.extend(args)
    
        result = subprocess.run(command, cwd=Absolute_path, capture_output=True, text=True, timeout=30)

        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        if not result.stdout.strip() and not result.stderr.strip():
            return "No output produced"
        return f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"
    
    except OSError as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python script at a path relative to the working directory, with optional command-line arguments, and returns its output or an error",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": { "type": "string", "description": "Path to the .py file to run, relative to the working directory."},
                "args": { "type": "array", "items": { "type": "string" }, 
                         "description": "Optional command-line arguments to pass to the script, one string per argument."}
            },
            "required": ["file_path"]
        },
    }
}

