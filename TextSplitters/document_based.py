from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=100,
    chunk_overlap=10,
)

code = """
class A:
    def f(self):
        print("Hello")

def add(a, b):
    return a + b
"""

chunks = splitter.split_text(code)

for chunk in chunks:
    print(chunk)
    print("=" * 50)