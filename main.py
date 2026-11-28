import streamlit as st
from assistant import ask_career_assistant

st.set_page_config(page_title="AI Career Assistant", page_icon="💼", layout="centered")

st.title("💼 AI Career Assistant")
st.caption("Describe the job you want. I'll search past job postings and suggest the best matches.")

with st.sidebar:
    st.header("About")
    st.write(
        "Results come from a database of historical job postings, "
        "not confirmed current vacancies."
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_query = st.chat_input("e.g. Python developer with machine learning experience")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Searching jobs..."):
            try:
                answer = ask_career_assistant(user_query)
            except Exception as e:
                answer = f"Something went wrong: {e}"
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
