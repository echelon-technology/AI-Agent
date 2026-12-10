import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import call_function

fake_call = types.FunctionCall(
    name="get_files_info",
    args={"directory": "."},
)

result = call_function(fake_call, verbose=True)
print(result)