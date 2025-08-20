from fastapi import FastAPI, Query
from groq import Groq
import json, random, os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=api_key)

# ----------------------
# Load datasets
# ----------------------
def load_questions():
    subjects = {}
    for file, subject in [
        ("knowledge_base/subjects/english.json", "English"),
        ("knowledge_base/subjects/science.json", "Science"),
        ("knowledge_base/subjects/math.json", "Math")
    ]:
        with open(file, "r") as f:
            subjects[subject] = json.load(f)["questions"]
    return subjects

with open("knowledge_base/templates/question_templates.json", "r") as f:
    templates = json.load(f)["question_templates"]

subjects = load_questions()

# ----------------------
# Pro-level Prompt for MCQ Generation
# ----------------------
PRO_MCq_PROMPT = """
You are an expert exam paper designer. Given the following question, create **exactly 4 multiple choice options**:

1. Ensure **one correct answer** and **three distractors**.
2. Distractors must be **plausible** and test **conceptual understanding**, not just recall.
3. Avoid obvious wrong answers; they should challenge critical thinking.
4. The options should be concise (max 12 words each).
5. Provide the output strictly in **JSON format** as:

{{
  "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
  "answer": "B"
}}

Question: {question}
"""

# ----------------------
# FastAPI App
# ----------------------
app = FastAPI(title="AI Question Paper Generator")

@app.get("/generate")
def generate_question_paper(
    subject: str = Query(..., description="Choose subject: English, Science, Math"),
    difficulty: str = Query("medium", description="Difficulty: easy, medium, hard"),
    num_questions: int = Query(5, ge=1, le=20, description="Number of questions")
):
    if subject not in subjects:
        return {"error": f"Invalid subject. Choose from {list(subjects.keys())}"}

    selected = [q for q in subjects[subject] if q["difficulty"] == difficulty]
    if not selected:
        return {"error": f"No questions found for subject={subject} difficulty={difficulty}"}

    questions = random.sample(selected, min(num_questions, len(selected)))
    paper = []

    for q in questions:
        # Safely get MCQ template
        mcq_templates = [t for t in templates if t["type"] == "multiple_choice"]
        if mcq_templates:
            template = random.choice(mcq_templates)
        else:
            template = {"type": "multiple_choice"}  # fallback

        prompt = PRO_MCq_PROMPT.format(question=q['text'])

        resp = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        try:
            mcq = json.loads(resp.choices[0].message.content)
        except Exception:
            mcq = {"options": [resp.choices[0].message.content], "answer": "A"}

        paper.append({
            "question": q["text"],
            "type": template["type"],
            "options": mcq["options"],
            "answer": mcq["answer"]
        })

    return {
        "subject": subject,
        "difficulty": difficulty,
        "questions": paper
    }

# ----------------------
# Run with: uvicorn app:app --reload
# ----------------------
