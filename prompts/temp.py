from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()

# Using Groq - free and fast API
# Get your free API key from: https://console.groq.com/keys
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

result = llm.invoke("Write a five line poem about nature.")
print(result.content)
