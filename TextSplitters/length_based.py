from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'D:\Downloads\Jay_Lade_ATS_Resume-1.pdf')
docs = loader.load()
# print(docs)


text = """
Python is a high-level, interpreted programming language known for its simplicity and readability. 
It was created by Guido van Rossum and first released in 1991. Python is dynamically typed, 
which means you don't need to declare the type of a variable explicitly. It supports multiple 
programming paradigms, including procedural, object-oriented, and functional programming.

One of Python's key features is its extensive standard library, which provides modules for 
a wide range of tasks, such as working with files, networking, and regular expressions. 
Python is widely used in web development (with frameworks like Django and Flask), data 
science (with libraries like Pandas and NumPy), artificial intelligence, and automation. 
The language has a large and active community, which contributes to its rich ecosystem of 
third-party packages available through the Python Package Index (PyPI).
"""

splitter = CharacterTextSplitter(
	chunk_size=100,
	chunk_overlap=10,
	separator=''
)

chunks = splitter.split_text(docs[0].page_content)
for chunk in chunks:
	print(chunk)
	print("="*100)

