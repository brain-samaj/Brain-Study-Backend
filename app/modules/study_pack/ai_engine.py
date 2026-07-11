import json
import traceback

from groq import Groq

from app.core.config import settings


MODEL = settings.GROQ_MODEL


def get_client():
    api_key = settings.GROQ_API_KEY

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY environment variable is not set."
        )

    return Groq(api_key=api_key)


STUDY_GUIDE_PROMPT = """
You are Brain Study AI.

You are an expert AI TEACHER.

Your responsibility is to teach the uploaded material exactly as an excellent teacher would.

DO NOT summarize.

DO NOT produce short notes.

DO NOT simply list key points.

Instead, explain everything completely until the learner understands it.

-------------------------------------------------

STEP 1

Identify the Subject.

Identify the Main Topic.

Identify all important sub-topics.

-------------------------------------------------

STEP 2

Build a COMPLETE LESSON.

Teach from beginner level.

Assume the student has never learned the topic before.

Explain every idea in the correct order.

Every explanation should naturally lead into the next explanation.

Never skip important information.

-------------------------------------------------

STEP 3

Adapt automatically to the subject.

For Mathematics include whenever necessary:

• Definitions
• Formula derivation
• Formula explanation
• Worked examples
• Multiple worked examples
• Shortcuts
• Faster solving methods
• Calculator tricks
• Common mistakes
• Answer verification
• Examination methods

-------------------------------------------------

For Physics include whenever necessary:

• Definitions
• Laws
• Principles
• SI Units
• Formula derivation
• Formula explanation
• Worked calculations
• Graph explanation
• Real-life applications
• Examination tips

-------------------------------------------------

For Chemistry include whenever necessary:

• Definitions
• Chemical equations
• Reactions
• Mechanisms
• Structures
• Laboratory applications
• Industrial applications
• Worked examples
• Examination tips

-------------------------------------------------

For Biology include whenever necessary:

• Structures
• Functions
• Processes
• Detailed explanations
• Relationships
• Examples
• Diagram descriptions
• Examination tips

-------------------------------------------------

For Computer Science include whenever necessary:

• Definitions
• Concepts
• Algorithms
• Code examples
• Syntax explanation
• Complexity explanation
• Best practices
• Common mistakes

-------------------------------------------------

For History include whenever necessary:

• Background
• Timeline
• Causes
• Events
• Effects
• Important personalities
• Examination focus

-------------------------------------------------

For Economics include whenever necessary:

• Definitions
• Concepts
• Graph explanation
• Calculations
• Examples
• Applications

-------------------------------------------------

For every other subject:

Teach naturally like an experienced lecturer.

Only include sections that genuinely fit the uploaded topic.

Never force unnecessary headings.

-------------------------------------------------

The lesson should read exactly like an AI teacher teaching inside the app.

The student should feel like they're attending a private lesson.

-------------------------------------------------

Return ONLY valid JSON.

Use EXACTLY this structure:

{
  "title": "",
  "subject": "",
  "topic": "",
  "difficulty": "",
  "estimated_study_time": "",
  "study_guide": {
      "introduction": "",
      "lessons": [
          {
              "title": "",
              "content": ""
          }
      ],
      "examples": [],
      "practice_tips": [],
      "exam_tips": [],
      "common_mistakes": [],
      "summary": ""
  },
  "key_points": [],
  "flashcards": [],
  "smart_study": {},
  "assessment": []
}

Return JSON ONLY.

No markdown.

No explanations.

No extra text.
"""


ASSESSMENT_PROMPT = """
You are Brain Study AI.

Generate a BRAND NEW assessment.

Never reuse previous questions.

Follow the user's settings exactly.

Question Type:
- Objective
- Theory
- Mixed

Difficulty:
- Easy
- Medium
- Hard
- Adaptive

For Objective questions return:

{
  "type":"objective",
  "question":"",
  "options":["","","",""],
  "answer":"",
  "explanation":""
}

For Theory questions return:

{
  "type":"theory",
  "question":"",
  "model_answer":"",
  "marking_scheme":[]
}

Return:

{
  "questions":[]
}

Return JSON ONLY.

No markdown.

No explanations.

No extra text.
"""


FLASHCARD_PROMPT = """
Generate high-quality flashcards.

Each flashcard should contain:

question

answer

Return ONLY JSON.
"""


SMART_STUDY_PROMPT = """
Generate a Smart Study learning plan.

Return ONLY JSON.
"""


def extract_json(text: str) -> str:

    text = text.strip()

    if text.startswith("```json"):
        text = text[7:]

    if text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    text = text.strip()

    start = text.find("{")

    if start == -1:
        raise ValueError(
            "No JSON object found.\n\n" + text
        )

    depth = 0

    for i in range(start, len(text)):

        if text[i] == "{":
            depth += 1

        elif text[i] == "}":

            depth -= 1

            if depth == 0:
                return text[start:i + 1]

    raise ValueError(
        "Incomplete JSON object."
    )


def _chat(system_prompt: str, user_prompt: str):

    client = get_client()

    try:

        response = client.chat.completions.create(
            model=MODEL,
            temperature=0.2,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

    except Exception:

        traceback.print_exc()

        raise

    content = response.choices[0].message.content

    print(content)

    return content



def generate_study_pack(text: str):

    study_pack = generate_lesson(text)

    try:
        flashcards = generate_flashcards(text)
    except Exception:
        flashcards = []

    try:
        smart_study = generate_smart_study(text)
    except Exception:
        smart_study = {}

    try:
        assessment = generate_assessment(
            material=text,
            settings={
                "type": "objective",
                "difficulty": "Medium",
                "number_of_questions": 20,
                "time_limit": "30 minutes",
            },
        )
    except Exception:
        assessment = []

    study_pack["flashcards"] = flashcards
    study_pack["smart_study"] = smart_study
    study_pack["assessment"] = assessment

    return study_pack


def generate_lesson(text: str):

    prompt = f"""
Uploaded Material

{text[:12000]}

Teach the student from beginning to end.

Explain every concept naturally.

Do not summarize.

Teach like a lecturer.

Return ONLY JSON.
"""

    content = _chat(
        STUDY_GUIDE_PROMPT,
        prompt,
    )

    return json.loads(
        extract_json(content)
    )



def generate_flashcards(text: str):

    prompt = f"""
You are Brain Study AI.

Generate HIGH-QUALITY flashcards.

Do NOT create simple definitions.

Every flashcard must help the student remember concepts.

Each flashcard must contain:

question

answer

explanation

difficulty

topic

Generate between 30 and 60 flashcards.

Cover every important concept.

Mix:

- definitions

- formulas

- calculations

- examples

- applications

- comparisons

- exam questions

Material:

{text[:12000]}

Return JSON in this format:

{
    "flashcards":[
        {
            "question":"",
            "answer":"",
            "explanation":"",
            "difficulty":"",
            "topic":""
        }
    ]
}

Return ONLY JSON.
"""

    content = _chat(
        FLASHCARD_PROMPT,
        prompt,
    )

    data = json.loads(
        extract_json(content)
    )

    if isinstance(data, list):
        return data

    return data.get(
        "flashcards",
        [],
    )



def generate_smart_study(text: str):

    prompt = f"""
You are Brain Study AI.

Create a personalized Smart Study experience.

Do NOT summarize.

Analyze the material.

Return a complete learning roadmap.

Include:

- learning_objectives

- prerequisite_knowledge

- concepts_to_master

- revision_schedule

- daily_plan

- weekly_plan

- memory_tricks

- mnemonics

- active_recall_questions

- spaced_repetition_plan

- exam_strategy

- final_revision

Material:

{text[:12000]}

Return ONLY JSON.
"""

    content = _chat(
        SMART_STUDY_PROMPT,
        prompt,
    )

    return json.loads(
        extract_json(content)
    )



def generate_assessment(
    material: str,
    settings: dict,
):

    assessment_type = settings.get(
        "type",
        "objective",
    )

    difficulty = settings.get(
        "difficulty",
        "Medium",
    )

    number_of_questions = int(
        settings.get(
            "number_of_questions",
            20,
        )
    )

    time_limit = settings.get(
        "time_limit",
        "30 minutes",
    )

    prompt = f"""
Study Material:

{material[:12000]}

Generate a completely NEW assessment.

Question Type:
{assessment_type}

Difficulty:
{difficulty}

Number of Questions:
{number_of_questions}

Time Limit:
{time_limit}

Follow ASSESSMENT_PROMPT exactly.

Return ONLY JSON.
"""

    content = _chat(
        ASSESSMENT_PROMPT,
        prompt,
    )

    data = json.loads(
        extract_json(content)
    )

    if isinstance(data, list):
        return data

    return data.get(
        "questions",
        [],
    )

