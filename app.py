import streamlit as st

st.title("FAQ Chatbot")

faqs = {
    "what is python": "Python is a high-level programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI.",
    "what is streamlit": "Streamlit is a Python framework for building web apps."
}

user_question = st.text_input("Ask a question:")

if user_question:
    question = user_question.lower()
    answer = faqs.get(question, "Sorry, I don't know the answer to that question.")
    st.write("Answer:", answer)
