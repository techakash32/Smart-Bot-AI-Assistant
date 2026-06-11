from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def my_output(query):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": query}
        ],
        temperature=0.7,
        max_tokens=1024
    )

    return response.choices[0].message.content


# UI Development using Streamlit

st.set_page_config(page_title="SMART_BOT")
st.header("SMART_BOT")

user_input = st.text_input("Input", key="input")
submit = st.button("Ask your query")

if submit:
    response = my_output(user_input)
    st.subheader("The Response is:")
    st.write(response)