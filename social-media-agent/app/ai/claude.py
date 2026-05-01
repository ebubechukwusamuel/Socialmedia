import anthropic
from app.config import settings

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)


def generate_content(prompt: str, system_prompt: str = "", max_tokens: int = 2000) -> str:
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=max_tokens,
        system=system_prompt,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text


def chat(messages: list[dict], system_prompt: str = "", max_tokens: int = 1000) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=max_tokens,
        system=system_prompt,
        messages=messages
    )
    return response.content[0].text


def analyze_sentiment(text: str) -> str:
    prompt = f"Analyze the sentiment of this text and respond with only one word: positive, negative, or neutral.\n\nText: {text}"
    return generate_content(prompt, max_tokens=10).strip().lower()
