import os
from config import MAX_CHAR_LIMIT
from google.genai import types

def get_file_content(working_directory:str, file_path:str):
    full_path = os.path.abspath(
        os.path.join(working_directory, file_path)
    )

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(full_path, "r") as f:
            text = f.read(MAX_CHAR_LIMIT)

        if len(text) >= MAX_CHAR_LIMIT:
            text += f'[...File "{file_path}" truncated at 10000 characters]'

        return text
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Read a file in the specified directory and return the first {MAX_CHAR_LIMIT} characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to read from and return text from, relative to the working directory.",
            ),
        },
        required=["file_path"]
    ),
)
    

    
