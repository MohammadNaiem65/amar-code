from functions.get_files_info import get_files_info

result_one = f"Result for current directory:\n{get_files_info("calculator", ".")}"
result_two = f"Result for 'pkg' directory:\n{get_files_info("calculator", "pkg")}"
result_three = f"Result for 'bin' directory:\n{get_files_info("calculator", "/bin")}"
result_four = f"Result for '../' directory:\n{get_files_info("calculator", "../")}"

print(result_one)
print(result_two)
print(result_three)
print(result_four)
