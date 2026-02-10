import streamlit as st
from utils import needs_real_time_data, google_search, get_gemini_response


st.set_page_config(page_title="Gemini Real-Time Chatbot", layout="wide")


st.title("Gemini AI Chatbot with Memory + Real-Time Search")


if "history" not in st.session_state:
    st.session_state.history = []


user_input = st.chat_input("Ask something...")


for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


if user_input:
    st.session_state.history.append({"role": "user", "content": user_input})


    with st.chat_message("user"):
        st.write(user_input)


    real_time_info = ""


    if needs_real_time_data(user_input):
        real_time_info = google_search(user_input)


    gemini_history = []
    for msg in st.session_state.history:
        gemini_history.append({"role": msg["role"], "parts": [msg["content"]]})


    if real_time_info:
        gemini_history.append({
        "role": "user",
        "parts": [f"Use this real-time data to answer the user's question:\n{real_time_info}"]
    })


    response = get_gemini_response(gemini_history)


    st.session_state.history.append({"role": "assistant", "content": response})


    with st.chat_message("assistant"):
        st.write(response)