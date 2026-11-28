import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from openai.types.chat import ChatCompletionMessageParam
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys


def main():
    load_dotenv() # find .env and add to os.environ
    api_key = os.environ.get("OPENROUTER_API_KEY") # fetch and add key

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY not found. Set it in your .env file before running.")
    
    # Instance for communicating with models
    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    )

    # Create Parser Object
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Type prompt")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    if args.verbose:
        print("User prompt:", args.user_prompt)
    
    for _ in range(20):

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )

        if not response.usage:
            raise RuntimeError("Failed API request!")
        
        if args.verbose:
            print("Prompt tokens:", response.usage.prompt_tokens)
            print("Response tokens:", response.usage.completion_tokens)
        
        message = response.choices[0].message
        messages.append(message)  # type: ignore

        if message.tool_calls:
            for tool_call in message.tool_calls:
                if tool_call.type == "function":
                    result_message = call_function(tool_call, args.verbose)
                    if result_message["content"] is None:
                        raise Exception("content is empty!")
                    if args.verbose:
                        print(f"-> {result_message['content']}")
                    messages.append(result_message) # type: ignore        
        else:
            print(message.content)
            break
    else:
        print("Error: Hit iteration limit as agent did not produce a final response", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
