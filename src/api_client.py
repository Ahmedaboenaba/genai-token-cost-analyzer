
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def get_chat_completion(prompt: str):

    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("MODEL_NAME", "gpt-4o-mini")

    if not api_key:
        print("Error: OPENAI_API_KEY is missing!")
        return None

    try:
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create( #responsible for sending the prompt to the OpenAI API and receiving the response
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response

    except Exception as e:
        print(f"API Error: {e}")
        return None
