from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from dotenv import load_dotenv
import os

llm = HuggingFacePipeline.from_model_id(
    model_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 500},
    
)
chat_model = ChatHuggingFace(llm=llm)
response = chat_model.invoke("Hello, how are you?")
print(response.content)