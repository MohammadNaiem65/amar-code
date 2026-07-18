from functions.get_files_info import get_files_info


result = {
  "res_one": get_files_info("calculator", "."),
  "res_two": get_files_info("calculator", "/bin"),
  "res_three": get_files_info("calculator", "../"),
  "res_four": get_files_info("calculator", "main.py")
}

print(result)
