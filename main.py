import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function
from config import MAX_ITERS


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Chatbot using Gemini API")
    parser.add_argument("user_prompt", type=str, help="The prompt to send to the Gemini API")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")
    
    for _ in range(MAX_ITERS):
        try:
            res = generate_content(client, messages, args.verbose)
            if res:
                print(f"Response:\n{res}")
                
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    exit(1)

def generate_content(client: genai.Client, messages: list[types.Content], verbose: bool) -> str | None:
    response = client.models.generate_content(
        model = os.environ.get("MODEL", "gemini-3.1-flash-lite"),
        contents = messages,
        config = types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
    )

    if response.usage_metadata is None:
        raise RuntimeError("Failed API request")

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)
    
    function_responses: list[types.Part] = []
    
    if not response.function_calls:
        return response.text
        
    for function_call in response.function_calls:
        try:
            function_call_res = call_function(function_call, verbose)
            
            if not function_call_res.parts:
                raise Exception(f"Function call result has no parts: {function_call_res}")
            if not function_call_res.parts[0].function_response:
                raise Exception(f"Function call result part has no function response: {function_call_res.parts[0]}")
            if not function_call_res.parts[0].function_response.response:
                raise Exception(f"Function call result part has no function response content: {function_call_res.parts[0].function_response}")
            
            if verbose:
                print(f"-> {function_call_res.parts[0].function_response.response}")

            function_responses.append(function_call_res.parts[0])
        except Exception as e:
            print(f"Error: {str(e)}")
            
    messages.append(types.Content(role="user", parts=function_responses))
        

if __name__ == "__main__":
    main()
                