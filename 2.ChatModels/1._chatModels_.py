from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()

model = ChatGroq(model_name="llama-3.1-8b-instant",temperature=1.9)
result = model.invoke("Write a 5 line poem on cricket")
print(result.content)