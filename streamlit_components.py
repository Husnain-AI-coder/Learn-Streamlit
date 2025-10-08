import streamlit as st

st.title("Hello streamlit")
st.write("This is my first app")
st.header("This is header")
st.write("This is my first app")
st.subheader("This is a subheader")
st.text("Normal text line")
st.markdown("**Bold text** and *italic text*")

# User input

# st.text_input("Please enter your input: ")
name = st.text_input("Enter your name:")
age = st.number_input("Enter your age: ", min_value=0, max_value=100)
color = st.selectbox("Favourite color:",['red','green','yellow'])

if st.button("Submit"):
    st.write(f"Hello {name}, your age is {age}, and your favorite color is {color}.")

# Displaying Data

import pandas as pd

data = pd.DataFrame({
    "Nmae":["A","B","C"],
    "score":[90, 80, 70]
})
st.write("### Table Example:")
st.dataframe(data)

st.write("### Chart Example:")
st.bar_chart(data["score"])

# Uploading Files

st.file_uploader("upload a csv file", type="csv")

# Layouts and organization

# Sidebar for filters or settings
st.sidebar.title("settings")
st.sidebar.selectbox("Choose Model:",["gpt","Deepseek","Anthropic"])

# Showing results and Messages

st.success("Operation successful")
st.warning("This is warning ⚠️")
st.error("Something went wrong ❌")
st.info("You can try other functions as well to get result")

# Using python logic and functions

def add(x,y):
    return x + y
x = st.number_input("Enter the first number: ")
y = st.number_input("Enter the second number: ")

if st.button("Add"):
    result = add(x,y)
    st.success(f"The sum is: {result}")

# Handling state

st.session_state.count = 0

if st.button("increase"):
    st.session_state.count  += 1

st.write("Counter:",st.session_state.count)

# Adding good look
st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=200)
st.markdown("<h4 style='color: green;'>Welcome to my AI Dashboard!</h4>", unsafe_allow_html=True)
