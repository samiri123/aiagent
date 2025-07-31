import os
from config import FILE_CHARACTER_LIMIT

def get_file_content(working_directory, file_path):
    abs_path_wd = os.path.abspath(working_directory)
    abs_path_full = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_path_full.startswith(abs_path_wd):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_path_full):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abs_path_full, mode="r") as f:
            content = f.read(FILE_CHARACTER_LIMIT)
            if os.path.getsize(abs_path_full) > FILE_CHARACTER_LIMIT:
                content += (
                    f'[...File "{file_path}" truncated at {FILE_CHARACTER_LIMIT} characters]'
                )
    except Exception as e:
        return f"ERROR: File could not be read: {e}"

    