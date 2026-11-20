from functions.get_file_content import get_file_content

function_calls = [lambda: print(get_file_content("calculator", "main.py")), 
                  lambda: print(get_file_content("calculator", "pkg/calculator.py")), 
                  lambda: print(get_file_content("calculator", "/bin/cat")), 
                  lambda: print(get_file_content("calculator", "pkg/does_not_exist.py"))]

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

for call in function_calls:
    call()


