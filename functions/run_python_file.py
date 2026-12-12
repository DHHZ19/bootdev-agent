
import os
import subprocess

from openai.types.chat import ChatCompletionFunctionToolParam


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        allowed_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(allowed_working_directory, file_path))

        if os.path.commonpath([allowed_working_directory, target_dir]) != allowed_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_dir]

        if args:
            command.extend(args)
        try:
            output = subprocess.run(command, cwd=allowed_working_directory, check=True, capture_output=True,text=True, timeout=30)
            res = ''
            if output.returncode != 0:
                res += f'Process exited with code {output.returncode} \n'
            if output.stderr == '' and output.stdout == '':
                res += 'No output produced \n'
            res += f"STDOUT: {output.stdout}\n"
            res += f"STDERR: {output.stderr}\n"
            return res
        except subprocess.CalledProcessError as e:
            return f"Error: executing Python file: {e}"
    except OSError as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file: ChatCompletionFunctionToolParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "executes the file, (must be a python file)",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
                "file_path": {
                    "type": "string",
                    "description": "A directory or file name of the file to execute",
                },
                "args": {
                    "type": "list[str]",
                    "description": "arguments to pass when running the file",
                },
            "required": ["file_path", "args"]
            },
        },
    },
}
