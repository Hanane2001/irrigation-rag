import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing!")

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL"),
    temperature=0,
    max_tokens=200,
)

response = llm.invoke(
    "Explain agricultural irrigation in simple Arabic."
)

print(response.content)
