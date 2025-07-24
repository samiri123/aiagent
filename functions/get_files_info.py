import os
from config import FILE_CHARACTER_LIMIT


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"
    
def get_file_content(working_directory, file_path):
    abspath_wd = os.path.abspath(working_directory)
    abspath_target_file = os.path.join(abspath_wd, os.path.abspath(file_path))
    if not abspath_target_file.startswith(abspath_wd):
        f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(file_path):
        f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abspath_target_file, "r") as f:
            file_content_string = f.read(FILE_CHARACTER_LIMIT)
        if len(file_content_string) == FILE_CHARACTER_LIMIT:
            file_content_string += (
                    f'[...File "{file_path}" truncated at {FILE_CHARACTER_LIMIT} characters]'
                )
        return file_content_string
    except Exception as e:
        return f"Error: reading of file {file_path} caused an error: {e}"