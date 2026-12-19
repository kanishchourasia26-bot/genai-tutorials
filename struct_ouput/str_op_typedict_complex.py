from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from typing import TypedDict, Annotated, Optional

load_dotenv()
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6,
    groq_api_key=os.getenv("GROQ_API_KEY")
)


class Review(TypedDict):
    key_themes: Annotated[list[str], "write down all the key themes discussed in a list"]
    summary: Annotated[str, "A brief summary of the paragraph"]
    sentiment: Annotated[str, "The sentiment behind this review"]
    pros: Annotated[Optional[list[str]], "write down all the pros inside the list"]
    cons: Annotated[Optional[list[str]], "write down all the cons inside the list"]


structured_model = llm.with_structured_output(Review)

result = structured_model.invoke(
    """The hardware is great, but the software feels bloated.
    There are too many pre-installed apps that I can't remove.
    Also, the UI looks outdated compared to other brands.
    Hoping for a software update to fix this."""
)
print(result)