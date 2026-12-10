from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(function_call_part, verbose=False):
	'''
	enable LLM to call functions from available_functions list
	'''

	if verbose:
		print(f'Calling function: {function_call_part.name}({function_call_part.args})')
	else:
		print(f" - Calling function: {function_call_part.name}")

 
	arguments = dict(function_call_part.args)
	arguments['working_directory'] = './calculator'
	function_name = function_call_part.name

	functions = {
		'get_file_content': get_file_content,
		'get_files_info': get_files_info,
		'run_python_file': run_python_file,
		'write_file': write_file,
	}

	# does function exist
	if function_name not in functions:
		return types.Content(
			role="tool",
			parts=[
				types.Part.from_function_response(
					name=function_name,
					response={"error": f"Unknown function: {function_name}"},
				)
			],
		)

	# store result of function called through functions map
	function_result = functions[function_name](**arguments)

	return types.Content(
		role="tool",
		parts=[
			types.Part.from_function_response(
				name=function_name,
				response={"result": function_result},
			)
		],
	)