from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

prompt1 = ChatPromptTemplate.from_template(
    template="Generate a tweet about this {topic}"
)
prompt2 = ChatPromptTemplate.from_template(
    template="Generate a Linkedin Post about {topic}"
)
model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

parser = StrOutputParser()

# chain = RunnableSequence(prompt, model, parser)
chain2 = RunnableParallel({
    "tweet":RunnableSequence(prompt1 , model , parser),
    "linkedin_post":RunnableSequence(prompt2 , model , parser)
})
# RunnablePassthrough
# RunnableLambda
print(chain2.invoke({"topic": "Indian Elections"}))