# from dotenv import load_dotenv

# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# from pydantic import BaseModel, Field

# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

# load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-3-4b-it",
#     max_new_tokens=512,
#     task="text-generation",
# )

# model = ChatHuggingFace(llm=llm)


# class UserFrameworkInfo(BaseModel):
#     language: str = Field(description="Language of the user")
#     framework: str = Field(description="Framework used by the user")
#     version: str = Field(description="Version of the framework")
#     reason: str = Field(description="Reason for using the framework")

# parser = PydanticOutputParser(pydantic_object=UserFrameworkInfo)
# template = PromptTemplate(
#     template='Give 3 fact about {topic} \n {format_instruction} ',
#     input_variables=['topic'],
#     partial_variables={'format_instruction':parser.get_format_instructions()}
# )

# chain = template | model | parser 
 
# # prompt = template.invoke({'topic':'LangChain'})

# # response = model.invoke(prompt)

# # final_result = parser.parse(response.content)
# final_result = chain.invoke({'topic':'LangChain'})

# print(final_result)



from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-3-4b-it",
    max_new_tokens=512,
    task="text-generation",
)
model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name:str = Field(description="Name of the person")
    age:int = Field(description="Age of the person")
    isStudent:bool = Field(description="Is the person a student?")
    city:str = Field(description="City of the person")

parser = PydanticOutputParser(pydantic_object=Person)
template = PromptTemplate(
    template="Generate the name, age,student or not and {place}  \n {format_instruction} ",
    input_variables=["place"],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

chain = template | model | parser

final_result = chain.invoke({'place' : "India"})
print(final_result)