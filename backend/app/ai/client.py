from openai import OpenAI
from app.ai.feature_flags import is_enabled

client = OpenAI()

def ask_ai(prompt: str):
    if not is_enabled("AI_ENABLED"):
        return None

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
