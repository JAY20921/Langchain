from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

# Using a fast supported model provided by Groq
llm = ChatGroq(model_name="llama-3.1-8b-instant", api_key=os.getenv("GROQ_API_KEY"))
result = llm.invoke("Tell me a joke for a 5 year old")
print(result.content)