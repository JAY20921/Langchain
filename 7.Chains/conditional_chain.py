from dotenv import variables
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda, RunnablePassthrough
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-3-4b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

parser= StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(
        description='Give the sentiment of the feedback'
    )

parser2 = PydanticOutputParser(pydantic_object=Feedback)
prompt1 = PromptTemplate(
    template="Classify the sentiment of the following text and return either Positive or Negative \n {feedback} \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={'format_instructions':parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2

# branch_chain = RunnableBranch(
#     (condition1,chain), #if true chain
#     (condition2,chain2), # if false chain2
#     default chain 

# )
prompt2 = PromptTemplate(
    template='Write an appropiate feedback to this positive feedback \n {feedback}',
    input_variables=['feedback']
)
prompt3 = PromptTemplate(
    template='Write an appropiate feedback to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain = RunnableBranch(
    (lambda x: x["sentiment_obj"].sentiment == 'positive', prompt2 | model | parser), 
    (lambda x: x["sentiment_obj"].sentiment == 'negative', prompt3 | model | parser), 
    RunnableLambda(lambda x: "Could not find sentiment")
)

chain = RunnablePassthrough.assign(sentiment_obj=classifier_chain) | branch_chain

result = chain.invoke({'feedback' : 'I love the product, it is very useful'})
print(result)
chain.get_graph().print_ascii()