import argparse
import os
from pathlib import Path

from dotenv import dotenv_values
from openai import OpenAI

from call_functions import available_functions, call_functions
from prompts import system_prompt


def main():
    env_path = Path(__file__).with_name(".env.openai")
    api_key = dotenv_values(env_path, interpolate=False).get("OPENAI_API_KEY")
    if not api_key:
        api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Check the 1Password .env.openai mount.")

    client = OpenAI(base_url="https://api.openai.com/v1", api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    user_prompt = args.user_prompt
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}]


    for _ in range(20):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")



def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:
    response = client.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=messages,
        tools=available_functions,
    )

    message = response.choices[0].message

    if response.usage == None:
        raise RuntimeError("Issue with model response from OpenAI")

    if verbose:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    messages.append(message)

    if not message.tool_calls:
        return message.content

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
                    continue
        result_message = call_functions(tool_call, verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")

        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)

    return None


if __name__ == "__main__":
    main()
