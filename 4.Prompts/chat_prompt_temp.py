# pyrefly: ignore [missing-import]
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage,HumanMessage, AIMessage
domain = input("Enter the domain: ")
topic = input("Enter the topic: ")
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} assistant."),
    ("human", "Explain in simple terms {topic}")
])
prompt = chat_template.invoke({"domain": domain, "topic": topic})
print(prompt)