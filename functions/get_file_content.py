from os import path

from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:
  try:
    working_dir_abs_path = path.abspath(working_directory)
    target_abs_path = path.normpath(path.join(working_dir_abs_path, file_path))
    
    common_path = path.commonpath([working_dir_abs_path, target_abs_path])
    is_valid_sub_file = common_path == working_dir_abs_path
    
    if(not is_valid_sub_file):
      return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if (not path.isfile(target_abs_path)):
      return f'Error: "{file_path}" is not a valid file'
        
    with open(target_abs_path, "r") as file:
      file_content = file.read(MAX_CHARS)
      
      if file.read(1):
        file_content+= f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
      return file_content
  except Exception as error:
    return f"Error: {error}"
