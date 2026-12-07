import argparse
import os

from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise ValueError("open router api key not found")

    client = OpenAI(
        base_url = "https://openrouter.ai/api/v1",
        api_key=api_key,
        )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    messages = [{"role": "user", "content": args.user_prompt}]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    if response.usage != None:
        print("Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
        print("Prompt tokens: " + str(response.usage.prompt_tokens))
        print("Response tokens: " + str(response.usage.completion_tokens))
        print("Response: " + str(response.choices[0].message.content))
    else:
        raise ValueError("Issue with model response from openrouter")


if __name__ == "__main__":
    main()
