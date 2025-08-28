import sys
import os
from dotenv import load_dotenv
from google import genai



def main():
    # print("Hello from py-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)
    model = "gemini-2.0-flash-001"

    # prompt_content = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    input_prompt = ""
    if len(sys.argv) > 1:
        input_prompt = sys.argv[1]

    if input_prompt == "":
        # raise ValueError("No input prompt provided")
        print("No input prompt provided")
        sys.exit(1)

    response = client.models.generate_content(model=model, contents=input_prompt)
    print(response.text)
    # print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    # print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
