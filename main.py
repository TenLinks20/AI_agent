import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


def generate_content(client: genai.Client, messages: list[types.Content], verbose=False):
    response = client.models.generate_content(
            model='gemini-2.0-flash-001', 
            contents=messages
        )
    print("---------------")
    print(response.text)

    if verbose:
        print(f"User prompt: {messages}")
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