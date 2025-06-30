import os
import subprocess


def run_python_file(working_directory, file_path):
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
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

		if not os.path.exists(abs_file_path):
			return f'Error: File "{file_path}" not found.'

		if not os.path.isfile(abs_file_path):
			return f'Error: "{file_path}" is not a regular file.'

		if not file_path.lower().endswith('.py'):
			return f'Error: "{file_path}" is not a Python file.'

	except Exception as e:
		return f'Error: {str(e)} - checking file access'

	try:
		
		# Run the run_python_file using subprocess
		result = subprocess.run(
			["python3", abs_file_path],
			capture_output=True,
			text=True,
			timeout=30,
			cwd=abs_working_dir
		)

		# Format output
		output_parts = []

		if result.stdout.strip():
			output_parts.append("STDOUT:\n" + result.stdout.strip())
		if result.stderr.strip():
			output_parts.append("STDERR:\n" + result.stderr.strip())
		if result.returncode != 0:
			output_parts.append(f"Process exited with code {result.returncode}")

		print(f'OUTPUT::  {output_parts}')

		return "\n\n".join(output_parts) if output_parts else "No output produced."

	except Exception as e:
		return f"Error: executing Python file: {e}"
