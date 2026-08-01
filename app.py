import streamlit as st
from resume_analyzer import analyze_resume

st.set_page_config(
    page_title="AI Resume Screening Assistant",
    page_icon="📄",
    layout="wide"
)

# ---------------- Sidebar ---------------- #

st.sidebar.title("About")

st.sidebar.info(
    """
### AI Resume Screening Assistant

Built using:

- Streamlit
- LangChain
- Groq
- Prompt Engineering
- Pydantic Structured Output
"""
)

# ---------------- Main UI ---------------- #

st.title("📄 AI Resume Screening Assistant")

st.markdown(
    """
This application compares a candidate's **Resume** with a **Job Description**
and provides an AI-powered hiring analysis.
"""
)

st.write("Upload the resume and paste the Job Description.")

uploaded_file = st.file_uploader(
    "📂 Upload Resume (PDF)",
    type="pdf"
)

job_description = st.text_area(
    "📝 Paste Job Description",
    height=250
)

analyze = st.button("🚀 Analyze Resume")

# ---------------- Analysis ---------------- #

if analyze:

    if uploaded_file is None:
        st.error("Please upload a resume.")

    elif job_description.strip() == "":
        st.error("Please enter the Job Description.")

    else:

        with st.spinner("🔍 Analyzing Resume..."):

            analysis = analyze_resume(
                uploaded_file,
                job_description
            )

        st.success("✅ Analysis Completed!")

        st.markdown("---")

        # ---------- Score & Recommendation ---------- #

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                label="📊 Resume Score",
                value=f"{analysis.resume_score}%"
            )

        with col2:
            st.metric(
                label="📌 Recommendation",
                value=analysis.recommendation
            )

        st.markdown("---")

        # ---------- Skills ---------- #

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Matching Skills")

            if analysis.matching_skills:
                for skill in analysis.matching_skills:
                    st.success(skill)
            else:
                st.info("No matching skills found.")

        with col2:

            st.subheader("❌ Missing Skills")

            if analysis.missing_skills:
                for skill in analysis.missing_skills:
                    st.error(skill)
            else:
                st.success("No missing skills.")

        st.markdown("---")

        # ---------- Optional Fields ---------- #

        if hasattr(analysis, "strengths"):

            st.subheader("💪 Strengths")

            for strength in analysis.strengths:
                st.write(f"• {strength}")

        if hasattr(analysis, "weaknesses"):

            st.subheader("⚠ Weaknesses")

            for weakness in analysis.weaknesses:
                st.write(f"• {weakness}")

        if hasattr(analysis, "interview_preparation"):

            st.subheader("🎯 Interview Preparation")

            for point in analysis.interview_preparation:
                st.write(f"• {point}")

        st.markdown("---")

        st.caption("Developed using ❤️ Streamlit • LangChain • Groq")