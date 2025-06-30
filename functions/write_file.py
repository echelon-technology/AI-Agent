import os


def write_file(working_directory, file_path, content):
	try:
		abs_working_dir = os.path.abspath(working_directory)

		# Resolve file_path relative to working_directory if not absolute
		if os.path.isabs(file_path):
			abs_file_path = os.path.abspath(file_path)
		else:
			abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

	except Exception as e:
		return f'Error: {str(e)} - write_file() getting absolute paths'

	try:
		# Ensure file is inside the working directory
		if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

		# Ensure parent directory exists (create if needed)
		parent_dir = os.path.dirname(abs_file_path)
		os.makedirs(parent_dir, exist_ok=True)

		# Write (overwrite) file content
        with open(abs_file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

	except Exception as e:
		return f'Error: {str(e)} - checking file access and validity'