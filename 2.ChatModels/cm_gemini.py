from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# Use the latest Gemini model as recommended by Google
model = ChatGoogleGenerativeAI(model='gemini-3.8-flash')

result = model.invoke('What is the capital of India')

print(result.content)