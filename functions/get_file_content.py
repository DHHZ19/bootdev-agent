import os

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        allowed_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(allowed_working_directory, file_path))

        valid_target_dir = os.path.commonpath([allowed_working_directory, target_dir]) == allowed_working_directory

        if valid_target_dir:
            file_path = target_dir
            if not os.path.isfile(file_path):
                return f'Error: File not found or is not a regular file: "{file_path}"'
            with open(file_path, 'r') as file:
                content = file.read(10000)
                if file.read(1):
                    content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
        else:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    except OSError as e:
        return f'Error: {e}'
