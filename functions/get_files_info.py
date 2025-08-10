import os

def get_files_info(working_directory, directory="."):
    full_path = os.path.abspath(
        os.path.join(working_directory, directory)
    )

    contents = [f"Result for '{directory}' directory:"]
    if not full_path.startswith(os.path.abspath(working_directory)):
        contents.append(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        return "\n".join(contents)

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    for file in os.listdir(full_path):
        file_path = os.path.join(full_path, file)
        isdir = os.path.isdir(file_path)
        file_size = os.path.getsize(file_path)
        contents.append(f"- {file}: file_size={file_size} bytes, is_dir={isdir}")
    
    return "\n".join(contents)

