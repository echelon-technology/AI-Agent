from google.genai import types
from functions.schema_get_files_info import schema_get_files_info
from functions.schema_get_file_content import schema_get_file_content
from functions.schema_write_file import schema_write_file
from functions.schema_run_python_file import schema_run_python_file

available_functions = types.Tool(
	function_declarations=[
		schema_get_files_info,
		schema_get_file_content,
		schema_write_file,
		schema_run_python_file,
	]
)
