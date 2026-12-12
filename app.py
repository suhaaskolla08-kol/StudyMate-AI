import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="StudyMate AI", page_icon="📚", layout="centered")

st.title("📚 StudyMate AI")
st.write("Your AI study partner: understand topics, make revision notes, and practise with quizzes.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "OpenAI API key",
        value=os.getenv("OPENAI_API_KEY", ""),
        type="password",
        help="Your key is used only for requests from this app. Do not share it or commit it to GitHub.",
    )
    model = st.selectbox("Model", ["gpt-4.1-mini", "gpt-4.1"], index=0)
    st.caption("Add your API key to enable live AI responses.")

topic = st.text_input("What topic are you studying?", placeholder="e.g. Encapsulation in Java")
level = st.selectbox("Explanation level", ["Beginner", "Intermediate", "Exam preparation"])
task = st.radio(
    "Choose a study tool",
    ["Explain a topic", "Create revision notes", "Generate MCQs", "Make flashcards"],
    horizontal=False,
)
extra = st.text_area(
    "Extra instructions (optional)",
    placeholder="e.g. Keep it concise and include one Java example.",
    height=80,
)

def build_prompt(topic: str, task: str, level: str, extra: str) -> str:
    common = (
        f"Student level: {level}. Topic: {topic}. "
        "Use accurate, student-friendly language. Structure the answer with clear headings."
    )
    instructions = {
        "Explain a topic": "Explain the topic step by step. Include a simple real-world analogy, key points, and one relevant example.",
        "Create revision notes": "Create concise exam-ready revision notes with definitions, key points, important terms, and a short summary.",
        "Generate MCQs": "Create 10 multiple-choice questions with four options each. Give the correct answer and a one-sentence explanation after each question.",
        "Make flashcards": "Create 10 flashcards in Q&A format. Keep each answer short and useful for revision.",
    }
    return f"{common}\nTask: {instructions[task]}\nAdditional instructions: {extra or 'None'}"

if st.button("Generate study material", type="primary", use_container_width=True):
    if not topic.strip():
        st.warning("Enter a topic first.")
    elif not api_key.strip():
        st.error("Add an OpenAI API key in the sidebar to generate live AI content.")
    else:
        try:
            client = OpenAI(api_key=api_key.strip())
            with st.spinner("StudyMate is preparing your material..."):
                response = client.responses.create(
                    model=model,
                    input=build_prompt(topic.strip(), task, level, extra.strip()),
                )
            st.subheader("Your study material")
            st.markdown(response.output_text)
            st.download_button(
                "Download as text",
                data=response.output_text,
                file_name="studymate-notes.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as exc:
            st.error(f"Could not generate a response: {exc}")

st.divider()
st.caption("Built with Python, Streamlit, and the OpenAI API. Verify important facts with your course material.")
