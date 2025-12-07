import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.call_function import available_functions, call_function
from functions.prompts import system_prompt


def generate_content(client, messages, verbose):
    """Runs up to 20 model steps until a final text response is produced."""

    for step in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt,
                ),
            )
        except Exception as e:
            print(f"Error while generating content: {e}")
            return

        if not response.candidates:
            print("Model did not return any candidates.")
            return

       
        if verbose and response.usage_metadata:
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        finished = False
        final_text = None
        tool_parts_collected = []
        saw_function_call = False

        # Process ALL candidates (usually one)
        for candidate in response.candidates:
            messages.append(candidate.content)

            for part in candidate.content.parts:                
                if part.function_call:
                    saw_function_call = True

                    function_result = call_function(part.function_call, verbose=verbose)

                    if (
                        not function_result.parts
                        or not function_result.parts[0].function_response
                    ):
                        raise RuntimeError("Function did not return a function_response")

                    for rpart in function_result.parts:
                        if rpart.function_response:
                            tool_parts_collected.append(rpart)

                
                if part.text:
                    final_text = part.text

        if tool_parts_collected:
            messages.append(
                types.Content(
                    role="user",
                    parts=tool_parts_collected,
                )
            )

        if not saw_function_call and final_text:
            print("Response:")
            print(final_text)
            finished = True

        if finished:
            return

    print("Stopped after 20 iterations without a final answer.")


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to Gemini")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)],
        )
    ]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    generate_content(client, messages, args.verbose)


if __name__ == "__main__":
    main()
