from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-3-4b-it",
    task="text-generation"
)
model1 = ChatHuggingFace(llm=llm)


model2 = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=1.25
)

prompt1 = PromptTemplate(
    template='Generate short and simple notes for the following text \n {text} ',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 5 short question and answers about the following text \n "{text}" ',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes={notes} \n quiz={quiz}' ,

    input_variables=['notes' , 'quiz']
)

parser = StrOutputParser()
# Using Runnable for parallel chains
parallel_chain = RunnableParallel(
    {
        'notes' : prompt1 | model1 | parser,
        'quiz' : prompt2 | model2 | parser
    }
)

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

text = """  
    Machine learning Topic : Linear Regression
    Linear regression is a type of supervised machine learning algorithm that is used for regression task.
    It is a linear model that assumes a linear relationship between the independent variable(s) and the dependent variable.
    The goal of linear regression is to find the best-fitting line that minimizes the sum of the squared errors between the predicted and actual values.
    Regression goal is to predict a continuous output
    Classification goal is to predict a discrete output (categories)
    Types of regression : 
    1. Linear Regression
    2. Logistic Regression
    3. Polynomial Regression
    4. Ridge Regression
    5. Lasso Regression
    6. Elastic Net Regression
    
    1. Simple Linear Regression:
        Involves a single independent variable predicting a continuous dependent variable
        Uses the equation y = b0 + b1x (where y is dependent variable, x is independent variable, b0 is intercept and b1 is slope)
        Simple linear regression is used to model the linear relationship between two continuous variables.     
        
    2. Multiple Linear Regression:
        Involves multiple independent variables predicting a continuous dependent variable
        Uses the equation y = b0 + b1x1 + b2x2 + ... + bnxn (where y is dependent variable, x1, x2, ..., xn are independent variables, b0 is intercept and b1, b2, ..., bn are coefficients)
        Multiple linear regression is used to model the linear relationship between multiple independent variables and a dependent variable.  
    3. Polynomial Regression:
        Involves non linear relationship between independent variable(s) and dependent variable
        Uses the equation y = b0 + b1x + b2x^2 + ... + bnx^n (where y is dependent variable, x is independent variable, b0 is intercept and b1, b2, ..., bn are coefficients)
        Polynomial regression is used to model the non linear relationship between independent variable(s) and dependent variable.  
        
    4. Ridge Regression:
        Regularization technique used to prevent overfitting in linear regression
        Adds a penalty term to the loss function that discourages large coefficients
        Helps to reduce model complexity and improve generalization performance      
    
    5. Lasso Regression:
        Regularization technique used to prevent overfitting in linear regression
        Adds a penalty term to the loss function that discourages large coefficients
        Helps to reduce model complexity and improve generalization performance
    6. Elastic Net Regression:
        Regularization technique used to prevent overfitting in linear regression
        Adds a penalty term to the loss function that discourages large coefficients
        Helps to reduce model complexity and improve generalization performance

"""


result = chain.invoke({'text': text})
print(result)