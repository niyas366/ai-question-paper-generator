import streamlit as st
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
# Streamlit UI
# ----------------------
st.title("📘 AI Question Paper Generator")

subject = st.selectbox("Choose Subject", list(subjects.keys()))
difficulty = st.selectbox("Select Difficulty", ["easy", "medium", "hard"])
num_questions = st.slider("Number of Questions", min_value=1, max_value=20, value=5)

if st.button("Generate Question Paper"):
    selected = [q for q in subjects[subject] if q["difficulty"] == difficulty]
    if not selected:
        st.error(f"No questions found for {subject} - {difficulty} level")
    else:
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

        # Display paper
        for idx, p in enumerate(paper, 1):
            st.subheader(f"Q{idx}. {p['question']}")
            for opt in p["options"]:
                st.write(opt)
            st.markdown(f"**Correct Answer:** {p['answer']}")
