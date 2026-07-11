import json
import os

from groq import Groq


def generate_assessment(text: str, question_type: str, num_questions: int) -> dict:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY environment variable is not set."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
You are an AI exam generator.

Generate a {question_type} assessment with exactly {num_questions} questions.

Return ONLY valid JSON in this format:

{{
  "title": "...",
  "questions": [
    {{
      "question": "...",
      "type": "{question_type}",
      "options": ["A","B","C","D"],
      "answer": "..."
    }}
  ]
}}

TEXT:
{text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You generate structured assessments."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except Exception:
        return {
            "title": "Assessment",
            "questions": [],
        }
