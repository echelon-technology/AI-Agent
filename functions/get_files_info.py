import os
import sys


def get_files_info(working_directory, directory=None):  # working_directory,

	try:
		# working_directory = '/Users/nik/workspace/github.com/echelon-technology/AI-Agent'
		abs_working_dir = os.path.abspath(working_directory)

		if os.path.isabs(directory):
			abs_target_dir = os.path.abspath(directory)
		else:
			abs_target_dir = os.path.abspath(os.path.join(abs_working_dir, directory))
	except Exception as e:
		return f'Error: {str(e)} - getting absolute paths'

	try:
		# should LLM have be allowed access to directory
		if os.path.commonpath([abs_working_dir, abs_target_dir]) != abs_working_dir:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

		if not os.path.isdir(abs_target_dir):
			return f'Error: "{directory}" is not a directory'
	except Exception as e:
		return f'Error: {str(e)} - checking directory access and if dir'


	try:
		# print output
		# output_lines = list(map(format_entry, os.listdir(directory)))
		output_lines = list(map(lambda name: format_entry(name, abs_target_dir), os.listdir(abs_target_dir)))
		return ("\n".join(output_lines))
	except Exception as e:
		return f'Error: {str(e)} - generating output'


''' Target format
- README.md: file_size=1032 bytes, is_dir=False
- src: file_size=128 bytes, is_dir=True
- package.json: file_size=1234 bytes, is_dir=False
'''
def format_entry(name, directory):
	full_path = os.path.join(directory, name)
	size = os.path.getsize(full_path)
	is_dir = os.path.isdir(full_path)
	return f"- {name}: file_size={size} bytes, is_dir={is_dir}"
