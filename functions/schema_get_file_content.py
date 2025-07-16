from google.genai import types


schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description="Read specified file and return its content. Truncated to 10,000 lines and constrained to the working directory.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"working_directory": types.Schema(
				type=types.Type.STRING,
				description="The working directory",
			),
			"directory": types.Schema(
				type=types.Type.STRING,
				description="The directory to look for the specified file in relative to the working directory. If not found, return appropriate error.",
			),
		},
	),
)
