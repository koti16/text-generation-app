import os
from pathlib import Path
from urllib import response
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")

# Initialize Groq client
client = Groq(api_key=api_key)

# Select model
MODEL_NAME = "openai/gpt-oss-120b"


def generate_text(prompt, system_prompt,temperature):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )

    print("Finish reason:", response.choices[0].finish_reason)

    return response.choices[0].message.content      