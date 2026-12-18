#  AI Coding Agent

An AI-powered coding agent built with Python and OpenRouter. It uses Large Language Models (LLMs) and function calling to understand user instructions, explore project files, read source code, execute Python scripts and create or modify files.

The project explores how LLMs can interact with real Python tools through an iterative agent workflow.

---

##  Features

- **LLM Integration:** Connects to OpenRouter using the OpenAI Python SDK.
- **Prompt Engineering:** Uses a system prompt to guide the agent's behaviour and tool selection.
- **Function Calling:** Allows the LLM to select and request custom Python functions.
- **File Navigation:** Lists files and directories, including file sizes.
- **File Reading:** Reads source code and other text files, with a configurable character limit.
- **Python Execution:** Runs Python scripts with optional command-line arguments.
- **File Writing:** Creates new files and overwrites existing files.
- **Iterative Agent Loop:** Executes tool calls, processes their results and continues the conversation until a final response is generated.
- **Verbose Mode:** Displays tool calls, execution results and token usage.

##  Technologies

| Technology | Purpose |
|---|---|
| Python 3.14+ | Core application |
| OpenRouter | LLM API access |
| OpenAI Python SDK | API communication and tool calling |
| uv | Dependency and project management |
| python-dotenv | Environment variable management |
| JSON | Tool arguments and calculator output |
| unittest | Calculator unit testing |

##  Project Structure

```text
my_agent/
│
├── main.py                  # Main agent application and LLM loop
├── prompts.py               # System instructions
├── call_function.py         # Tool dispatch and execution
├── config.py                # Configuration settings
│
├── functions/
│   ├── get_files_info.py    # Directory listing
│   ├── get_file_content.py  # File reading
│   ├── run_python_file.py   # Python script execution
│   └── write_file.py        # File creation and modification
│
├── calculator/
│   ├── main.py              # Calculator CLI
│   ├── tests.py             # Calculator unit tests
│   └── pkg/
│       ├── calculator.py    # Expression evaluation
│       └── render.py        # JSON output formatting
│
├── test_get_files_info.py
├── test_get_file_content.py
├── test_run_python_file.py
├── test_write_file.py
│
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

##  How It Works

The agent follows an iterative tool-calling workflow:

1. **User Input:** The user provides an instruction through the command line.
2. **System Instructions:** The application combines the user prompt with instructions defined in `prompts.py`.
3. **LLM Request:** The conversation and available function schemas are sent to the model through OpenRouter.
4. **Tool Selection:** The LLM decides which available function is appropriate for the request.
5. **Tool Execution:** `call_function.py` maps the requested function name to its Python implementation.
6. **Tool Response:** The function executes and returns its result to the conversation.
7. **Iteration:** The updated conversation is sent back to the LLM, allowing it to perform additional operations.
8. **Final Response:** The agent returns a final answer when the model stops requesting tools.

The agent supports a maximum of 20 iterations per request.

##  Available Tools

The agent currently has four custom tools.

### 1. `get_files_info`

Lists files and directories within the configured working directory.

Returns information including:
- File names
- File sizes
- Whether an item is a directory

### 2. `get_file_content`

Reads the contents of a specified file.

Includes:
- Relative file path handling
- File existence validation
- Configurable character limit (`MAX_CHARS = 10,000`)
- Truncation handling

### 3. `run_python_file`

Executes Python scripts using `subprocess`.

Supports:
- Running Python files
- Optional command-line arguments
- Capturing standard output and standard error
- Execution timeout of 30 seconds
- Basic path and file validation

### 4. `write_file`

Creates or overwrites files within the configured working directory.

Supports:
- Creating files
- Creating parent directories when necessary
- Writing text content
- Returning execution status

##  Installation

### Prerequisites

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- An [OpenRouter API key](https://openrouter.ai/)

### 1. Clone the repository

```bash
git clone https://github.com/nassah15/my_agent.git
cd my_agent
```

### 2. Install dependencies

The project uses uv for dependency management.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

The application loads the API key using `python-dotenv`.

**Important:** Never commit your `.env` file or expose your API credentials.

##  Usage

Run the agent from the project root.

### Basic prompt

```bash
uv run python main.py "Hello, what can you do?"
```

### List project files

```bash
uv run python main.py "List all files in the calculator project"
```

### Read a source file

```bash
uv run python main.py "Read calculator/main.py"
```

### Execute a Python script

```bash
uv run python main.py "Run calculator/main.py with the expression 3 + 5"
```

### Enable verbose mode

```bash
uv run python main.py "Inspect the calculator project" --verbose
```

Verbose mode displays:
- User prompt
- Prompt and response token usage
- Requested function names
- Function arguments
- Tool execution results

##  Example: AI Agent in Action

The following example demonstrates the agent completing a multi-step task using its tools.

**User instruction:**

```text
Use the calculator project to calculate 10 + 5 * 2.
First inspect the necessary files, then execute the
calculator and tell me the result.
```

**Agent workflow:**

```text
1. get_files_info
   └── Inspects the calculator directory

2. get_file_content
   └── Reads main.py

3. get_files_info
   └── Inspects the pkg directory

4. get_file_content
   └── Reads pkg/calculator.py

5. run_python_file
   └── Executes main.py with the expression
       10 + 5 * 2

6. LLM
   └── Processes the execution result and
       provides the final answer
```

**Actual execution result:**

```json
{
  "expression": "10 + 5 * 2",
  "result": 20
}
```

**Final response:**

```text
The result of evaluating the expression
10 + 5 * 2 using the calculator is 20.
```

This demonstrates how the LLM can inspect a project, choose appropriate tools, execute code and use the returned results to answer a user instruction.

##  Testing

The repository includes tests for the filesystem tools and calculator functionality.

### Calculator unit tests

Run:

```bash
uv run python calculator/tests.py
```

The calculator tests cover:

- Addition
- Subtraction
- Multiplication
- Division
- Operator precedence
- Complex expressions
- Empty expressions
- Invalid operators
- Insufficient operands

### Tool testing scripts

The repository also includes individual scripts for testing the custom tools:

```bash
uv run python test_get_files_info.py
uv run python test_get_file_content.py
uv run python test_run_python_file.py
uv run python test_write_file.py
```

These scripts exercise normal operations and selected error cases.

##  What I Learned

Through this project, I explored and implemented:

- Integrating Large Language Models into Python applications.
- Writing system prompts to guide LLM behaviour.
- Understanding function calling and tool schemas.
- Building an iterative AI agent loop.
- Connecting LLM decisions to actual Python functions.
- Managing conversation history and tool responses.
- Working with filesystem operations and subprocesses.
- Handling API communication and environment variables.
- Using uv for Python dependency management.
- Writing unit tests with `unittest`.

##  Future Possibilities

Potential areas for further development include:

- Additional development tools.
- More advanced multi-step task execution.
- Improved agent planning.
- Conversation persistence.
- Additional programming language support.
- More comprehensive automated testing.

##  Author

Developed as a personal project to explore Python, Large Language Models, prompt engineering, function calling and AI agent architectures.
