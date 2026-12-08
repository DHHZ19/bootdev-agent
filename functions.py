import os

from config import MAX_CHARS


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
