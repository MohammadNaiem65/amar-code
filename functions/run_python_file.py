from os import path
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
  try:
    working_dir_abs_path = path.abspath(working_directory)
    target_abs_path = path.normpath(path.join(working_dir_abs_path, file_path))
    
    is_valid_target = path.commonpath([working_dir_abs_path, target_abs_path]) == working_dir_abs_path
    
    if (not is_valid_target):
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
      
    # Check target is valid file
    is_valid_file = path.isfile(target_abs_path)
    if (not is_valid_file):
      return f'Error: "{file_path}" does not exist or is not a regular file'
    
    is_python_file = file_path.endswith(".py")
    if (not is_python_file):
      return f'Error: "{file_path}" is not a Python file'
    
    # Run the file
    command = ["python", target_abs_path]
    
    if (args):
      command.extend(args)
      
    result = subprocess.run(command, cwd=working_dir_abs_path, capture_output=True, text=True, timeout=30)
    
    output = []
        
    if (result.returncode != 0):
      output.append(f"Process exited with code {result.returncode}")
    
    if (result.stderr):
      output.append(f"STDERR: {result.stderr}")
      
    if (result.stdout):
      output.append(f"STDOUT: {result.stdout}")
      
    if (not output):
      return "No output produced"
    
    return "\n".join(output)
  except Exception as error:
    return f"Error: executing Python file: {error}"
