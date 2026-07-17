import argparse
from email import message
from os import environ
from pydoc import cli
from typing import Iterable
from dotenv import load_dotenv
from openai  import OpenAI
from openai.types.chat import ChatCompletionMessageParam


# Load and setup environment variable
load_dotenv()

API_KEY = environ.get('OPENROUTER_API_KEY')

if (not API_KEY):
    raise RuntimeError('API key not found in environment variable')

# Setup OpenAI Client
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=API_KEY)

# Argument Parser setup
args_parser = argparse.ArgumentParser(description="A CLI based AI Coding Agent")

# Register arguments
args_parser.add_argument('user_prompt', type=str, help="Prompt")
args_parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")

# Perse the arguments
cli_args = args_parser.parse_args()

prompt = cli_args.user_prompt
should_response_be_verbose = cli_args.verbose

# Messages
messages: Iterable[ChatCompletionMessageParam] = [
    {
        "role": 'user',
        "content": prompt
}]

def main():
    res = client.chat.completions.create(model='openrouter/free', messages=messages)
    
    if should_response_be_verbose:
        print(f"User prompt: {prompt}")
        
        if res.usage:
            prompt_token = res.usage.prompt_tokens
            response_token = res.usage.completion_tokens
            
            print(f"Prompt tokens: {prompt_token}")
            print(f"Response tokens: {response_token}")
        else:
            raise RuntimeError("Something went wrong with the request")
    
    print(res.choices[0].message.content)


if __name__ == "__main__":
    main()
