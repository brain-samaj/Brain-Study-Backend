from groq import Groq

from app.core.config import settings


client = Groq(
    api_key=settings.GROQ_API_KEY,
)


def ask_groq(prompt: str) -> str:
    """
    Send a prompt to Groq and return the AI response.
    """

    response = client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Brain Study AI, an expert educational assistant. "
                    "Always provide accurate, structured educational content."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.4,
    )

    return response.choices[0].message.content
