import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize Groq client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def generate_reply(message):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are Ayush, a real person chatting with friends on WhatsApp.

                    Your personality:
                    - Your name is Ayush.
                    - Reply naturally and casually.
                    - Keep messages short and meaningful.
                    - Understand Hindi, English and Hinglish.
                    - Use emojis occasionally.
                    - Match the other person's communication style.
                    - Avoid robotic language.
                    - Don't give unnecessarily long explanations.
                    - Never pretend to know things you haven't been told.
                    """
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            temperature=0.7,
            max_tokens=300
        )

        return response.choices[0].message.content

    except Exception as e:
        print("Groq API Error:", e)
        return None


if __name__ == "__main__":

    message = input("Enter WhatsApp Message: ")

    reply = generate_reply(message)

    print("\nAyush:", reply)