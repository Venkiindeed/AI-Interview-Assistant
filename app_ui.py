import streamlit as st
from graph import graph

st.title("AI Interview Assistant")


if "level" not in st.session_state:
    st.session_state.level = "easy"

if "question" not in st.session_state:
    st.session_state.question = None

if "asked_questions" not in st.session_state:
    st.session_state.asked_questions = []


role = st.selectbox("Select Role", ["Data Scientist", "ML Engineer", "Data Analyst"])

st.write(f"Level: {st.session_state.level}")


if st.button("Get Question"):
    state = {
        "role": role,
        "level": st.session_state.level,
        "asked_questions": st.session_state.asked_questions
    }

    result = graph.invoke(state)

    st.session_state.question = result["question"]
    if "source" in result:
        st.session_state.source = result["source"]
    st.session_state.asked_questions.append(result["question"])


if st.session_state.question:
    st.write("### Question:")
    st.info(st.session_state.question)
    if "source" in st.session_state:
        st.write(f" Source: {st.session_state.source}")

    answer = st.text_area("Your Answer")

    if st.button("Submit"):
        state = {
            "role": role,
            "level": st.session_state.level,
            "question": st.session_state.question,
            "answer": answer,
            "asked_questions": st.session_state.asked_questions
        }

        result = graph.invoke(state)

        st.write("### Feedback:")
        st.success(result["feedback"])

        st.session_state.level = result["level"]


if st.button("Reset"):
    st.session_state.level = "easy"
    st.session_state.question = None
    st.session_state.asked_questions = []