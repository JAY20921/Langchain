from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
chat_template = ChatPromptTemplate([
    ('system','You are a helpful assistant.'),
    MessagesPlaceholder(variable_name='history'),
    ('human', '{query}')
])
import os
history = []
history_file = os.path.join(os.path.dirname(__file__), 'chat_history.txt')
with open(history_file) as f:
    history.extend(f.readlines())

print(history)

prompt = chat_template.invoke({'history':history, 'query':'How are you?'})

model = ChatGroq(model_name="llama-3.1-8b-instant")
result = model.invoke(prompt)
print(result.content)