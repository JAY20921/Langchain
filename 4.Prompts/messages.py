from Prompts.chat_bot import model
from langchain_core.messages import SystemMessage,HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
message = [
    SystemMessage(content="You are a very good at math."),
    HumanMessage(content="what is the square root of 144")
]
response = model.invoke(message)
AI_Message = AIMessage(content=response.content)
print(AI_Message)
message.append(AI_Message)
message.append(HumanMessage(content="what is the cube root of 1728"))
response = model.invoke(message)
AI_Message = AIMessage(content=response.content)
print(AI_Message)