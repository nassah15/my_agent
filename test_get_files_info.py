from functions.get_files_info import get_files_info

def print_with_header(header, func, *args):
    result = func(*args)
    print(f"{header}\n{result}")

print_with_header("Result for current directory:", get_files_info, "calculator", ".")
print_with_header("Result for 'pkg' directory:", get_files_info, "calculator", "pkg")
print_with_header("Result for '/bin' directory:", get_files_info, "calculator", "/bin")
print_with_header("Result for '../' directory:", get_files_info, "calculator", "../")
