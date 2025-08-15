import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import MAX_ITERATIONS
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
    
    
    for candidate in response.candidates:
        messages.append(candidate.content)

    print("---------------")
    if response.function_calls:
        for function_call_part in response.function_calls:
            output = call_function(function_call_part, verbose)
            messages.append(
                types.Content(
                    role="user",
                    parts=output.parts
                )
            )
            if not output.parts and not output.parts[0].function_response.response:
                raise ValueError("there is no response")
            if verbose:
                print(f"-> {output.parts[0].function_response.response}")

    else:
        final_output = ""
        if verbose:
            final_output += f"Prompt tokens: {response.usage_metadata.prompt_token_count}\n"
            final_output += f"Response tokens: {response.usage_metadata.candidates_token_count}\n"
        final_output += "Response:\n" + response.text
        return final_output
        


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

    
    for i in range(MAX_ITERATIONS):
        try:
            if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
                result = generate_content(client=client, messages=messages, verbose=True)
            else:
                result = generate_content(client=client, messages=messages)
            
            if result is not None:
                print(result)
                break
        except ValueError:
            print(f"No output in iteration {i}")
            continue
        except Exception as e:
            print(f"Error in iteration {i}: {e}")



if __name__ == "__main__":
    main()