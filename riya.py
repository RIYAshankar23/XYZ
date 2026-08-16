import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
base_url = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1")

if not api_key:
    print("❌ GROQ_API_KEY is missing from .env")
    exit()

client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

print("=" * 50)
print("       HEALTH AI - GROQ TEST")
print("=" * 50)
print("Type your question.")
print("Type 'exit' to quit.")
print("=" * 50)

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    if not question.strip():
        continue

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": """
You are a healthcare AI assistant prototype.
Provide general health information only.
Do not claim to diagnose diseases.
Do not prescribe or change medications.
For potentially serious symptoms, recommend seeking
appropriate professional medical care.
my creator name is riya shankar
"""
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.2
        )

        answer = response.choices[0].message.content

        print("\nAI:", answer)

    except Exception as e:
        print("\n❌ Error:", e)
