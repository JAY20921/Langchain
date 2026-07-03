from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

loader=WebBaseLoader('https://docs.langchain.com/oss/python/langchain/overview')

docs = loader.load()
print(len(docs))

model = ChatGroq(
    model='llama-3.3-70b-versatile',
    
)
parser = StrOutputParser()

prompt  = PromptTemplate(
    template='Answer the following \n {questions} from the following text below \n {text}',
    input_variables=['questions','text']
)
chain = prompt | model | parser

print(chain.invoke({'question':'What is the peak in this text', 'text': docs[0].page_content }))
