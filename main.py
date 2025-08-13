import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.references import available_functions
from functions.call_function import call_function


def generate_content(client: genai.Client, messages: list[types.Content], verbose=False):
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            )
        )
    print("---------------")
    if response.function_calls:
        for function_call_part in response.function_calls:
            output = call_function(function_call_part, verbose)
            if not output.parts and not output.parts[0].function_response.response:
                raise Exception("there is no response")
            if verbose:
                print(f"-> {output.parts[0].function_response.response}")

    else:
        print("Response:")
        print(response.text)

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    if len(sys.argv) < 2:
        print("No arguments provided.")
        sys.exit(1)

    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        generate_content(client=client, messages=messages, verbose=True)
    else:
        generate_content(client=client, messages=messages)


if __name__ == "__main__":
    main()