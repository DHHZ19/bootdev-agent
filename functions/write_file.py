import os

from openai.types.chat import ChatCompletionFunctionToolParam


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        allowed_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(allowed_working_directory, file_path))

        valid_target_dir = os.path.commonpath([allowed_working_directory, target_dir]) == allowed_working_directory

        if valid_target_dir:
            file_path = target_dir
            if os.path.isdir(file_path):
                return f'Error: Cannot write to "{file_path}" as it is a directory'
            os.makedirs(os.path.commonpath([allowed_working_directory, target_dir]), exist_ok=True)
            with open(file_path, 'w') as file:
                file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        else:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except OSError as e:
        return f'Error: {e}'


schema_write_file: ChatCompletionFunctionToolParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Takes in a string content and replaces the content in the file with the string content",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
                "file_path": {
                    "type": "string",
                    "description": "A directory or file name of the file to run",
                },
                "content": {
                    "type": "string",
                    "description": "The string content to add to the file",
                },
            "required": ["file_path", "content"]
            },
        },
    },
}
