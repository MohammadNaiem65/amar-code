from os import listdir, path
from openai.types.chat import ChatCompletionToolParam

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
    
    result = ""
    
    # Map directory
    dir_content = listdir(target_dir)
    total_item = len(dir_content)
    
    for index, item in enumerate(dir_content):
      item_abs_path = path.join(target_dir, item)
      
      is_directory = path.isdir(item_abs_path)
      item_size = path.getsize(item_abs_path)
      new_line = "" if index == total_item - 1 else "\n"
        
      result += f"- {item}: file_size={item_size} bytes, is_dir={is_directory}{new_line}"
      
    return result
  except Exception as error:
    return f"Error: {error}"


schema_get_files_info: ChatCompletionToolParam = {
  "type": "function",
  "function": {
    "name": "get_files_info",
    "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
    "parameters": {
      "type": "object",
      "properties": {
        "directory": {
          "type": "string",
          "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
      },
    }
    }
  }
}
