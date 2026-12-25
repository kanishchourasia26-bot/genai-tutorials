from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langchain_core.runnables import RunnableParallel

from dotenv import load_dotenv
import os
load_dotenv()
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

prompt1=PromptTemplate(
    template='generate a tweet about {topic}',
    input_variables=['topic']
)


prompt2=PromptTemplate(
   template='generate a linkedin post about {topic}',
   input_variables=['topic']
)

parser=StrOutputParser()

parallel_chain=RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'linkedin':RunnableSequence(prompt2,model,parser)
})

print(parallel_chain.invoke({'topic':'AI'}))