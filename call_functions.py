import json
from collections.abc import Callable

from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_file_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_write_file,
    schema_run_python_file
]


def call_functions(tool_call, verbose: bool = True) -> dict:

    function_map: dict[str, Callable[..., str]] = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "write_file": write_file,
        "run_python_file": run_python_file
    }

    function_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments or "{}")
    arguments["working_directory"] = "./calculator"

    if verbose:
        print(f" - Calling function: {function_name}({arguments})")
    else:
        print(f" - Calling function: {function_name}")

    #call the func
    if function_map[function_name]:
        return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": function_map[function_name](**arguments)
        }
    else:
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }
