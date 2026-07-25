from os import makedirs, path, write


def write_file(working_directory: str, file_path: str, content: str) -> str:
  try:
    working_dir_abs_path = path.abspath(working_directory)
    file_abs_path = path.normpath(path.join(working_dir_abs_path, file_path))
    
    # Validate the target file
    common_path = path.commonpath([working_dir_abs_path, file_abs_path])
    is_valid_file = common_path == working_dir_abs_path
    
    if(not is_valid_file):
      return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # Check if the path is dir
    is_dir = path.isdir(file_abs_path)
    if (is_dir):
      return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    # Create parent dirs
    file_parent_dirs = path.dirname(file_abs_path)
    
    makedirs(file_parent_dirs, exist_ok=True)
    
    # Write file
    with open(file_abs_path, 'w') as file:
      file.write(content)
      
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
      
  except Exception as error:
    return f"Error: {error}"
