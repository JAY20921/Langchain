from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")