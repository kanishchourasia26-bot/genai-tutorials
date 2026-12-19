from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

messages=[
    SystemMessage(content="you are a helpful assistant"),
    HumanMessage(content="Tell me about lanfgchain")
]

result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)