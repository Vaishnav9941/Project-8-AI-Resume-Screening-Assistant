# 📄 AI Resume Screening Assistant

An AI-powered Resume Screening application that compares a candidate's resume with a job description and provides an intelligent hiring analysis using Large Language Models (LLMs).

---

## 🚀 Features

- 📂 Upload Resume (PDF)
- 📝 Paste Job Description
- 📊 Resume Match Score
- ✅ Matching Skills Detection
- ❌ Missing Skills Identification
- 📌 Hiring Recommendation
- ⚡ AI-powered Resume Analysis using Groq LLM

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Groq LLM
- Pydantic
- PyPDF
- Prompt Engineering

---

## 📁 Project Structure

```text
Project-8-AI-Resume-Screening-Assistant
│
├── app.py
├── resume_analyzer.py
├── schema.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── resumes/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Vaishnav9941/Project-8-AI-Resume-Screening-Assistant.git
```

Move inside the project

```bash
cd Project-8-AI-Resume-Screening-Assistant
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_groq_api_key
```

Run the application

```bash
streamlit run app.py
```

---

## 📷 Output

The application provides:

- Resume Score
- Matching Skills
- Missing Skills
- AI Recommendation

---

## 📚 Concepts Learned

- Prompt Engineering
- LangChain Chains
- Structured Output (Pydantic)
- Streamlit UI Development
- PDF Parsing
- Resume Analysis using LLMs

---

## 👨‍💻 Author

**Vaishnav Bhat**

Built as part of my Generative AI learning journey.