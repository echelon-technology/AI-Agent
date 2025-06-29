from functions.get_files_info import get_files_info as gfi 
from functions.get_file_content import get_file_content as gfc


print(gfc("calculator", "main.py"))
print(gfc("calculator", "pkg/calculator.py"))
print(gfc("calculator", "/bin/cat"))


