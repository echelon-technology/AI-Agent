from functions.get_files_info import get_files_info as gfi 
from functions.get_file_content import get_file_content as gfc
from functions.write_file import write_file as wf


print(wf("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(wf("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(wf("calculator", "/tmp/temp.txt", "this should not be allowed"))
