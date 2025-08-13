import os
from google.genai import types

def write_file(working_directory: str, file_path: str, content):
    full_path = os.path.abspath(
        os.path.join(working_directory, file_path)
    )
    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if  not os.path.exists(full_path):
        try:
            path_dir = os.path.dirname(full_path)
            os.makedirs(path_dir, exist_ok=True)
        except Exception as e:
            return f"Error: can't create path for '{file_path}': {e}"
        
    try:
        with open(full_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: can't write to '{file_path}': {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="write_file",
    description="write content to the file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
        

    

    
