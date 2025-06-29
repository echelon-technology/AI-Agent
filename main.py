import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types




# Initialize
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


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
    model="gemini-2.0-flash-001",
    contents=messages,
)



# Show output
print(response.text)

if verbose:
	print(f'User prompt: {prompt}')
	print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
	print(f'Response tokens: {response.usage_metadata.candidates_token_count}')

	
