from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict, Annotated
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)
# 1st prompt -> detailed report
template1 = PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

# 2nd prompt -> summary
template2 = PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)

prompt1 = template1.invoke({'topic':'rohit sharma'})
result1=llm.invoke(prompt1)

prompt2 = template2.invoke({'text':result1.content})
result2 = llm.invoke(prompt2)

print(result2.content)