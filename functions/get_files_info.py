import os
from google.genai import types


def get_files_info(working_directory: str, directory: str = ".") -> str: 
    res = "Result for current directory:\n" if directory == "." else f"Result for '{directory}' directory:\n"
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir:
            for entry in os.listdir(target_dir):
                entry_path = os.path.join(target_dir, entry)
                res += f"  - {entry}: file_size={os.path.getsize(entry_path)} bytes, is_dir={os.path.isdir(entry_path)}\n"
        else:
            res += f'    Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
            
        return res
    except Exception as e:
        return f"{res}    {str(e)}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            )
        }
    )
)