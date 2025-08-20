# 📘 AI Question Paper Generator

This project is an **AI-powered Question Paper Generator** built with **FastAPI** and **Groq LLM**. It automatically creates question papers from a structured knowledge base with pro-level multiple-choice questions.

---

## 🚀 Features

* Supports **English, Science, Math** subjects
* Questions are categorized by **difficulty levels**: Easy, Medium, Hard
* Generates **pro-level MCQs** with:

  * 1 correct answer
  * 3 plausible distractors
  * JSON-structured output
* REST API built using **FastAPI**
* Uses **Groq LLM** (LLaMA-3 / Qwen models)

---

## 📂 Project Structure

```
project_root/
│── knowledge_base/
│   ├── subjects/
│   │   ├── english.json
│   │   ├── science.json
│   │   └── math.json
│   └── templates/
│       └── question_templates.json
│── app.py                # FastAPI backend
│── requirements.txt       # Python dependencies
│── README.md              # Documentation
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-question-paper-generator.git
cd ai-question-paper-generator
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up API key

Create a **.env** file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## ▶️ Running the FastAPI Server

```bash
uvicorn app:app --reload
```

Access API docs at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📌 Example Usage

### API Request

```http
GET /generate?subject=Math&difficulty=medium&num_questions=5
```

### API Response

```json
{
  "subject": "Math",
  "difficulty": "medium",
  "questions": [
    {
      "question": "What is 12 × 8?",
      "type": "multiple_choice",
      "options": [
        "A. 92",
        "B. 96",
        "C. 108",
        "D. 88"
      ],
      "answer": "B"
    }
  ]
}
```

---

## 🛠️ Tech Stack

* **FastAPI** – Backend framework
* **Groq LLM (LLaMA-3, Qwen)** – Question generation
* **Python 3.10+**

---

## 📌 Next Steps

* Add **other question types** (True/False, Short Answer, Case Study)
* Add **PDF/Word export**
* Build a **frontend UI** (Streamlit or React)

---

## 👨‍💻 Author

Developed by **Muhammed Niyas** 🚀
