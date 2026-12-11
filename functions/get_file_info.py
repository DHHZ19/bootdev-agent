import os

from openai.types.chat import ChatCompletionFunctionToolParam


def get_files_info (working_directory: str, directory: str = ".") -> str:
    try:
        allowed_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(allowed_working_directory, directory))

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        valid_target_dir = os.path.commonpath([allowed_working_directory, target_dir]) == allowed_working_directory

        if valid_target_dir:
            files = os.listdir(target_dir)
            file_info_string = ''
            for file in files:
               file_and_path = target_dir + "/" + file
               fileinfo = os.stat(file_and_path)
               file_info_string += f'- {file}: file_size={fileinfo.st_size} bytes, is_dir={os.path.isdir(file_and_path)} \n'
            return file_info_string
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except OSError as e:
        return f'Error: {e}'

schema_get_files_info: ChatCompletionFunctionToolParam = {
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
