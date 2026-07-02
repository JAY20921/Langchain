# pyrefly: ignore [missing-import]
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)

prompt=PromptTemplate(
    template='What is the {topic} describe the topic.',
    input_variables=["topic"]
)

topic = input('Enter a topic')

formatted_topic= prompt.format(topic=topic)
blog_title = llm.invoke(formatted_topic)


print("Generated Blog Title: ", blog_title.content)