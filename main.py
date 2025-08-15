import sys
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt
from call_function import call_function, available_functions

def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    
    counter = 0
    while counter < 20:  # Fixed: proper loop condition
        try:
            response = generate_content(client, messages, verbose)
            counter += 1
            
            # Fixed: check for response.text properly
            if response and hasattr(response, 'text') and response.text:
                print("Final response:")
                print(response.text)
                break  # Fixed: break out of loop when done
                
        except Exception as e:
            print(f"ERROR: While generating content: {e}")
            counter += 1
            break  # Fixed: break on error to prevent infinite loop


def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], 
            system_instruction=system_prompt
        ),
    )
    
    # Fixed: properly handle candidates and add to messages
    candidates = response.candidates
    for candidate in candidates:
        # Fixed: use candidate.content.parts instead of just candidate.content
        messages.append(types.Content(role="model", parts=candidate.content.parts))
    
    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    # Check if there are function calls to execute
    if hasattr(response, 'function_calls') and response.function_calls:
        function_responses = []
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, verbose)
            if (
                not function_call_result.parts
                or not function_call_result.parts[0].function_response
            ):
                raise Exception("empty function call result")
            
            # Fixed: add function response as proper Content with user role
            function_response_content = types.Content(
                role="user", 
                parts=[function_call_result.parts[0]]
            )
            messages.append(function_response_content)
            
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])

        if not function_responses:
            raise Exception("no function responses generated, exiting.")
        
        # Return None to continue the loop
        return None
    else:
        # No function calls, return the response to end the loop
        return response


if __name__ == "__main__":  # Fixed: proper __name__ check
    main()