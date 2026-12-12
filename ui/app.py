import streamlit as st
from openai import OpenAI

SYSTEM_PROMPT = "You are Bruma, a helpful assistant. Answer concisely and never repeat yourself."

client = OpenAI(
    base_url="http://bruma-ie:8080/v1",
    api_key="not-needed"
)

st.title("Bruma")

# --- Sidebar: ------------------------------------------------------------
with st.sidebar:
    st.header("statusBar title")
    if st.button("button 1", use_container_width=True):
        # do something
        st.rerun()
    st.divider()
    if st.button("button 2", use_container_width=True):
        # do something else
        st.rerun()
    

# --- Chat ----------------------------------------------------------------
if "messages" not in st.session_state: # create msgs' list if doesn't exist
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="qwen",
            messages=st.session_state.messages,
            stream=True,
            max_tokens=256,
        )
        response = st.write_stream(stream)
        st.session_state.messages.append(
            {"role": "assistant", "content": response}
        )