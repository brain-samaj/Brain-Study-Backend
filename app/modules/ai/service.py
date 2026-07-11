import json

from app.modules.ai.client import ask_ai
from app.modules.ai.prompts import (
    SUMMARY_PROMPT,
    FLASHCARD_PROMPT,
    QUIZ_PROMPT,
    STUDY_GUIDE_PROMPT,
)


class AIService:

    def generate_summary(self, text: str):
        return ask_ai(
            SUMMARY_PROMPT.format(
                text=text[:30000]
            )
        )

    def generate_flashcards(self, text: str):
        response = ask_ai(
            FLASHCARD_PROMPT.format(
                text=text[:30000]
            )
        )

        try:
            return json.loads(response)
        except Exception:
            return {
                "raw": response
            }

    def generate_quiz(self, text: str):
        response = ask_ai(
            QUIZ_PROMPT.format(
                text=text[:30000]
            )
        )

        try:
            return json.loads(response)
        except Exception:
            return {
                "raw": response
            }

    def generate_study_guide(self, text: str):
        return ask_ai(
            STUDY_GUIDE_PROMPT.format(
                text=text[:30000]
            )
        )

    def process_document(self, text: str):

        return {
            "summary": self.generate_summary(text),
            "flashcards": self.generate_flashcards(text),
            "quiz": self.generate_quiz(text),
            "study_guide": self.generate_study_guide(text),
        }


ai_service = AIService()
