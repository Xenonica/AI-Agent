# AI Agent
Python AI Agent project from Boot.dev

## Overview
The agent is designed to work with a set of predefined functions that allow it to interact with the file system and execute Python code. The agent can be used to perform a variety of tasks, such as fixing a calculator app that is not starting correctly. The agent works by following these steps:

1. Accepts a coding task as input, for example: "fix my calculator app, it's not starting correctly"
2. Chooses from a set of predefined functions to work on the task, for example:
   - Scan the files in a directory
   - Read a file's contents
   - Overwrite a file's contents
   - Execute the Python interpreter on a file
3. Repeats step 2 until the task is complete (or it fails miserably, which is possible)

## Motivation
The motivation behind this project is to create an simple AI agent that can perform tasks and make decisions based on its environment. This project is designed to help developers understand how to build and implement AI agents using Python.

## Prerequisites
- Python 3.10+ installed
- The uv project/package manager
- Access to a Unix-like shell (e.g. zsh or bash)
- .env file with the following content:
```env
GEMINI_API_KEY=your_openai_api_key_here
MODEL=your_gemini_model_here
```

## Usage Example
```python
> uv run main.py "fix my calculator app, it's not starting correctly"
# Calling function: get_files_info
# Calling function: get_file_content
# Calling function: write_file
# Calling function: run_python_file
# Calling function: write_file
# Calling function: run_python_file
# Final response:
# Great! The calculator app now seems to be working correctly. The output shows the expression and the result in a formatted way.
```

## Functions
The agent has access to the following functions:
- `get_files_info()`: Scans the files in the current directory and returns their names and sizes.
- `get_file_content(filename: str)`: Reads the contents of a specified file and returns it as a string.
- `write_file(filename: str, content: str)`: Overwrites the contents of a specified file with the provided content.
- `run_python_file(filename: str)`: Executes a specified Python file and returns its output.