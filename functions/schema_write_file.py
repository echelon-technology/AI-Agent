from google.genai import types


schema_write_file = types.FunctionDeclaration(
	name="write_file",
	description="Overwrite or create file containing content at the specified path. Constrained to working directory",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"working_directory": types.Schema(
				type=types.Type.STRING,
				description="The working directory.",
			),
			"directory": types.Schema(
				type=types.Type.STRING,
				description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
			),
			"content": types.Schema(
				type=types.Type.STRING,
				description="The content to be written to the specified file",
			),
		},
	),
)
