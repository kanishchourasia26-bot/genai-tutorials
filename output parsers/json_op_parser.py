from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict, Annotated
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain.output_parsers import StruturedOutputParser ,ResponseSchema


load_dotenv()
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

parser=JsonOutputParser()

template = PromptTemplate(
    template='Give me name, age, city of a fictional person.\n{format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

chain = template | llm | parser
result = chain.invoke({})
print(result)
