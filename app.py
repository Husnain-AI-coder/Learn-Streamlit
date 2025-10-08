import streamlit as st
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# Page configuration

st.set_page_config(
    page_title="Smart Chat Assistant",
    page_icon="💬",
    layout="wide"
)

# App Header

st.markdown("""
    <h1 style='text-align: center; color: #4CAF50;'>🤖 Smart Chat Assistant</h1>
    <p style='text-align: center; color: gray;'>Ask me anything — powered by GPT-4o-mini</p>
    <hr>
""", unsafe_allow_html=True)

# Sidebar setting
st.sidebar.header("settings")

temperture = st.sidebar.slider("Creativity level (Temperture)",0.0,1.0,0.7)
st.sidebar.markdown("---")
st.sidebar.info(" Low temp means more accurate answers")

# Session state

if 'messages' not in st.session_state:
    st.session_state.messages = []

# chat function

def chat_gpt(prompt):
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages= st.session_state.messages + [{'role':'user', 'content': prompt}],
        temperature=temperture
    )
    return response.choices[0].message.content

# Display chat history

for message in st.session_state.messages:
    if message['role']== 'user':
        st.markdown(f"**you:** {message['content']}")
    else:
        st.markdown(f"**AI:** {message['content']}")

# User input or prompt

user_input = st.chat_input("Type your message here...")

if user_input:
    st.markdown(f"**You:** {user_input}")
    st.session_state.messages.append({'role':'user','content':user_input})

    with st.spinner("Thinking...."):
        ai_response = chat_gpt(user_input)

    # display AI Message

    st.markdown(f"**AI:** {ai_response}")
    st.session_state.messages.append({'role':'assistant',"content": ai_response})

# Clear chat button

if st.sidebar.button("Clear chat"):
    st.session_state.messages =[]

# Footer

st.markdown("""
    <hr>
    <p style='text-align: center; color: gray;'>
        Built using Streamlit and GPT-4o-mini
    </p>
""", unsafe_allow_html=True)
