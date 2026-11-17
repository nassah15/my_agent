import os
from dotenv import load_dotenv
from openai import OpenAI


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

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
            }
        ],
    )

    if not response.usage:
        raise RuntimeError("Failed API request!") 
    else:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)
    
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
