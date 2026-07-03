from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

textSplitter = SemanticChunker(
    HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"), 
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=1
)
sample= """ 
I've fixed the issues in your script and successfully run it!

Here are the issues that were causing it to fail and what I did to fix them:
Python is a high-level, interpreted programming language known for its simplicity and readability. 
It was created by Guido van Rossum and first released in 1991. Python is dynamically typed, 
which means you don't need to declare the type of a variable explicitly. It supports multiple 
programming paradigms, including procedural, object-oriented, and functional programming.

Missing Module: I noticed the script failed because langchain-experimental wasn't installed, so I ran pip install langchain-experimental for you.
Typo in the Import Name: text_slitter was corrected to text_splitter.
Invalid Embeddings Model: You were attempting to import OpenAIEmbeddings from langchain_groq, but langchain_groq does not provide an embeddings class (as Groq only provides Chat Models). I corrected the import to use from langchain_openai import OpenAIEmbeddings and replaced GroqAIEmbeddings() with OpenAIEmbeddings().
Note: If you specifically want to use free embeddings instead of OpenAI's, you can change it to use from langchain_huggingface import HuggingFaceEmbeddings and initialize HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2").

The script now executes successfully without any errors! Let me know if you want to swap the embeddings out or need anything else.
class A:
    def f(self):
        print("Hello")

def add(a, b):
    return a + b

"""

chunks = textSplitter.split_text(sample)
for chunk in chunks:
    print(chunk)
    print("="*100)
print(f"Number of chunks: {len(chunks)}")
