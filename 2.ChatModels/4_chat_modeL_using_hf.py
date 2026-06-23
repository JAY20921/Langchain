from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint
from dotenv import load_dotenv
import os
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="meta-llama/Meta-Llama-3-8B-Instruct", task='text-generation')
chat_model = ChatHuggingFace(llm=llm)
response = chat_model.invoke("Hello, how are you?")
print(response.content) 