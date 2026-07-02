from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq 
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
load_dotenv()


prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}?",
    input_variables=["topic"]
)

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=1.25
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic' : "LangChain"})

print(result)

chain.get_graph().print_ascii()