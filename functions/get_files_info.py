from os import path


def get_files_info(working_directory: str, directory: str = ".") -> str:  
  try:
    # Get working and target dir absolute path
    working_dir_abs_path = path.abspath(working_directory)
    target_dir = path.normpath(path.join(working_dir_abs_path, directory))
    
    if (not path.isdir(target_dir)):
      return f'Error: "{directory}" is not a directory'
    
    # Check if target dir valid (falls within working dir)
    common_path = path.commonpath([working_dir_abs_path, target_dir])
    is_valid_path = common_path == working_dir_abs_path
    
    if (not is_valid_path):
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    return f'Success: "{directory}" is within the working directory'
  except Exception as error:
    return f"Error: {error}"

get_files_info(".", "./path/to/target")
