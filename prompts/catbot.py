from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import streamlit as st
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

chat_history=[
    SystemMessage(content="you are an AI assistant")
]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))

    if user_input == 'exit':
        break

    result = llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ", result.content)

print(chat_history)