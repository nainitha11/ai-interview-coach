
import streamlit as st
import requests

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Interview Coach")
st.write("Your personal AI-powered interview preparation assistant")

menu = st.sidebar.selectbox(
    "Choose a Feature",
    ["Resume Analysis", "Generate Questions", "Evaluate Answer"]
)

API_URL = "http://127.0.0.1:8000"

if menu == "Resume Analysis":
    st.header("📄 Resume Analysis")

    resume = st.text_area("Paste your resume here")

    if st.button("Analyze Resume"):
        if resume.strip():
            response = requests.post(
                f"{API_URL}/analyze-resume",
                json={"resume_text": resume}
            )
            st.write(response.json()["analysis"])
        else:
            st.warning("Please enter your resume.")

elif menu == "Generate Questions":
    st.header("💡 Generate Interview Questions")

    role = st.text_input("Job Role", "Data Analyst")
    skills = st.text_input("Skills", "Python, SQL, Pandas")
    level = st.selectbox(
        "Experience Level",
        ["Beginner", "Intermediate", "Advanced"]
    )
    number = st.number_input(
        "Number of Questions", 1, 20, 5
    )

    if st.button("Generate Questions"):
        response = requests.post(
            f"{API_URL}/generate-questions",
            json={
                "role": role,
                "skills": skills,
                "level": level,
                "number": number
            }
        )
        st.write(response.json()["questions"])

elif menu == "Evaluate Answer":
    st.header("📝 Evaluate Your Answer")

    question = st.text_area("Interview Question")
    answer = st.text_area("Your Answer")

    if st.button("Evaluate Answer"):
        if question.strip() and answer.strip():
            response = requests.post(
                f"{API_URL}/evaluate-answer",
                json={
                    "question": question,
                    "answer": answer
                }
            )
            st.write(response.json()["evaluation"])
        else:
            st.warning("Please enter both fields.")
