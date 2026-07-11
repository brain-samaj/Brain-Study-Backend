SUMMARY_PROMPT = """
You are Brain Study AI.

Analyze the study material below.

Return ONLY Markdown.

Include:

# Title

## Executive Summary

## Key Concepts

## Important Definitions

## Formulae (if any)

## Exam Tips

Study Material:

{text}
"""

FLASHCARD_PROMPT = """
Create 20 flashcards.

Return JSON ONLY.

Format:

[
  {{
    "question":"...",
    "answer":"..."
  }}
]

Study Material:

{text}
"""

QUIZ_PROMPT = """
Generate 20 multiple choice questions.

Return JSON ONLY.

Format:

[
  {{
    "question":"...",
    "options":[
      "...",
      "...",
      "...",
      "..."
    ],
    "answer":"..."
  }}
]

Study Material:

{text}
"""

STUDY_GUIDE_PROMPT = """
Generate a complete study guide.

Include:

- Learning Objectives
- Concepts
- Examples
- Memory Tricks
- Common Exam Questions
- Final Revision Notes

Study Material:

{text}
"""
