from google.genai import types


schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
	description="Run specified Python file, constrained to the working directory.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"working_directory": types.Schema(
				type=types.Type.STRING,
				description="The working directory.",
			),
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The path to the desired Python file to run",
			),
		},
	),
)
