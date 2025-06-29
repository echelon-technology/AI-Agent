import os

def get_file_content(working_directory, file_path):

	try:
		abs_working_dir = os.path.abspath(working_directory)

		# Resolve file_path relative to working_directory if not absolute
		if os.path.isabs(file_path):
			abs_file_path = os.path.abspath(file_path)
		else:
			abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

	except Exception as e:
		return f'Error: {str(e)} - getting absolute paths'

	try:
		# Ensure file is inside the working directory
		if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

		# Ensure the target is a file
		if not os.path.isfile(abs_file_path):
			return f'Error: File not found or is not a regular file: "{file_path}"'
	except Exception as e:
		return f'Error: {str(e)} - checking file access and validity'

	try:
		with open(abs_file_path, "r", encoding="utf-8") as f:
			content = f.read()
			if len(content) > 10_000:
				truncation_notice = f'[...File "{file_path}" truncated at 10000 characters]'
				return content[:10_000] + truncation_notice
			return content
	except Exception as e:
		return f'Error: {str(e)} - reading file content'
