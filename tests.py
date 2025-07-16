from functions.get_files_info import get_files_info as gfi 
from functions.get_file_content import get_file_content as gfc
from functions.write_file import write_file as wf
from functions.run_python_file import run_python_file as runpy

# Write file tests
# print(wf("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
# print(wf("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
# print(wf("calculator", "/tmp/temp.txt", "this should not be allowed"))

# Run Python file tests
# print(runpy("calculator", "main.py"))
# print(runpy("calculator", "tests.py"))
# print(runpy("calculator", "../main.py"))
# print(runpy("calculator", "nonexistent.py"))