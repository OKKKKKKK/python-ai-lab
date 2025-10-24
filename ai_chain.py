import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_text(text: str) -> str:
    """Summarize input text using GPT"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful summarizer."},
            {"role": "user", "content": f"Summarize this text briefly: {text}"}
        ]
    )
    return response.choices[0].message.content.strip()

def translate_text(text: str, target_language: str = "French") -> str:
    """Translate summarized text to target language"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"You translate text to {target_language}."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content.strip()

def summarize_and_translate(text: str) -> dict:
    """Chain summary + translation"""
    summary = summarize_text(text)
    translation = translate_text(summary)
    return {
        "summary": summary,
        "translation": translation
    }
