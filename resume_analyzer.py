from pypdf import PdfReader
from dotenv import load_dotenv # This imports a function that reads your .env file
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from schema import ResumeAnalysis

load_dotenv() # This loads all environment variables into your Python program

api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    api_key = api_key
)

structured_llm = llm.with_structured_output(ResumeAnalysis)

prompt = ChatPromptTemplate.from_template(
    """
You are an experienced HR Recruiter.

Your task is to compare the candidate's Resume with the given Job Description.

Resume:
{resume}

Job Description:
{job_description}

Generate your response in EXACTLY the following format.

# 📊 Resume Match Score
Give a score out of 100 with a one-line explanation.

# ✅ Matching Skills
List all matching skills as bullet points.

# ❌ Missing Skills
List missing skills as bullet points.

# 💪 Candidate Strengths
List strengths as bullet points.

# ⚠ Candidate Weaknesses
List weaknesses as bullet points.

# 🎯 Interview Preparation
Suggest interview preparation points.

# 📌 Final Recommendation

Choose ONLY ONE:

- Strongly Recommend
- Recommend
- Consider
- Not Recommended

Explain your decision in 3-4 lines.

Keep the response clean, professional and easy to read.
"""
)

chain = prompt | structured_llm

def analyze_resume(uploaded_file, job_description):

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    response = chain.invoke(
        {
            "resume": text,
            "job_description": job_description
        }
    )

    return response