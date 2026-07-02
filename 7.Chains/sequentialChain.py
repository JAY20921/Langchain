from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Generate a detailed report on {topic}",
    input_variables=["topic"]
)

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)
parser = StrOutputParser()

chain1 = prompt | model | parser

prompt2 = PromptTemplate(
    template='Give me a 5 line summary of the text given below \n {text}',
    input_variables=['text']
)

chain2 = prompt2 | model | parser

chain = chain1 | chain2 

result = chain.invoke({'topic':'Recent Trends in Indian Job Market'})

# print(result)
chain.get_graph().print_ascii()