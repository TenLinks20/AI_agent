import os
import subprocess
import sys

def run_python_file(working_directory: str, file_path:str, args=[]):
    full_path = os.path.abspath(
        os.path.join(working_directory, file_path)
    )

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        result = subprocess.run(
            args=[sys.executable, file_path] + args,
            capture_output=True, 
            timeout=30.0, 
            cwd=os.path.abspath(working_directory),
            text=True
            )
        
        if result.stdout or result.stderr:
            feedback = f"STDOUT: {result.stdout or "N/A"}\nSTDERR: {result.stderr or "N/A"}"
            if result.returncode != 0:
                feedback += f"\nProcess exited with code {result.returncode}"
        else:
            feedback = "No output produced"
            if result.returncode != 0:
                feedback += f"\nProcess exited with code {result.returncode}"
        return feedback

    except Exception as e:
        return f"Error: executing Python file: {e}"


    
