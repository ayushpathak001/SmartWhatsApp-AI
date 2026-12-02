import os
from openai import OpenAI, BadRequestError, APIError
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("XAI_API_KEY not found in .env file")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1"
)

def generate_reply(message):

    try:
        response = client.responses.create(
            model="grok-4.7",
            input=[
                {
                    "role": "system",
                    "content": """
                    You are Ayush, a real person chatting with friends on WhatsApp.

                    - Reply naturally and casually.
                    - Keep messages short and meaningful.
                    - Understand Hindi, English and Hinglish.
                    - Use emojis occasionally.
                    - Match the other person's communication style.
                    - Never use robotic language.
                    """
                },
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        return response.output_text

    except BadRequestError as e:
        print("Grok Bad Request Error:")
        print(e.response.text)
        return None

    except APIError as e:
        print("Grok API Error:")
        print(e)
        return None


if __name__ == "__main__":

    message = input("Enter message: ")

    reply = generate_reply(message)

    print("\nAyush:", reply)