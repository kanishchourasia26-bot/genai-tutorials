from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict, Annotated
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.output_parsers import StrOutputParser


load_dotenv()
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)


prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

parser=StrOutputParser()

chain=prompt|llm|parser

result=chain.invoke({'topic':'rohit sharma'})
print(result)