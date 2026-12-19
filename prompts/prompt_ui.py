from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()

st.header('Researc tool')
input=st.text_input('enter your prompt')

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

if st.button('summarize') :
    st.text('Some random text')
    result=llm.invoke(input)
    st.write(result.content)
 