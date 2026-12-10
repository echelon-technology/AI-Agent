import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import call_function
from available_functions import available_functions
# from functions.get_file_content import get_file_content
# from functions.get_files_info import get_files_info
# from functions.run_python_file import run_python_file
# from functions.write_file import write_file


# Functions
# def call_function(function_call_part, verbose=False):
# 	'''
# 	enable LLM to call functions from available_functions list
# 	'''

# 	if verbose:
# 		print(f'Calling function: {function_call_part.name}({function_call_part.args})')
# 	else:
# 		print(f" - Calling function: {function_call_part.name}")

 
# 	arguments = dict(function_call_part.args)
# 	arguments['working_directory'] = './calculator'
# 	function_name = function_call_part.name

# 	functions = {
# 		'get_file_content': get_file_content,
# 		'get_files_info': get_files_info,
# 		'run_python_file': run_python_file,
# 		'write_file': write_file,
# 	}

# 	# does function exist
# 	if function_name not in functions:
# 		return types.Content(
# 			role="tool",
# 			parts=[
# 				types.Part.from_function_response(
# 					name=function_name,
# 					response={"error": f"Unknown function: {function_name}"},
# 				)
# 			],
# 		)

# 	# store result of function called through functions map
# 	function_result = functions[function_name](**arguments)

# 	return types.Content(
# 		role="tool",
# 		parts=[
# 			types.Part.from_function_response(
# 				name=function_name,
# 				response={"result": function_result},
# 			)
# 		],
# 	)





# Initialize
load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)


# System prompt & model
system_prompt = '''
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
'''
# model_name = 'gemini-2.0-flash-001'  # outdated
model_name = 'gemini-3.8-flash'


# Get user input
if len(sys.argv) < 1:
	print('Error: no input provided')
	sys.exit(1)

prompt = sys.argv[1]  # user input
verbose = '--verbose' in sys.argv


# Prompt
messages = [
	types.Content(role="user", parts=[types.Part(text=prompt)]),
]  # store conversation for context with each answer

response = client.models.generate_content(
	model=model_name,
	contents=messages,
	config=types.GenerateContentConfig(
	tools=[available_functions], system_instruction=system_prompt
	)
)



# Show output
print(response.text)
if response.function_calls:
	for function_call_part in response.function_calls:
		print(f'Calling function: {function_call_part.name}({function_call_part.args})')

if verbose:
	print(f'User prompt: {prompt}')
	print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
	print(f'Response tokens: {response.usage_metadata.candidates_token_count}')


