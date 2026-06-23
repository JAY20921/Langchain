from typing import TypedDict, Annotated,Optional,List
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model_name="llama-3.3-70b-versatile")
class Review(TypedDict):
    key_themes: Annotated[List[str], "Write the key themes in the review"]
    summary: Annotated[str, "Summary of the review"]
    sentiment: Annotated[str, "Sentiment of the review"]
    pros: Annotated[List[str], "List the pros of the topic"]
    cons: Annotated[List[str], "List the cons of the topic"]
    recomondation : Annotated[Optional[List[str]], "Recommendation of the topic"]
    reasoning : Annotated[Optional[List[str]], "Reasoning of the topic"]
structured_output = model.with_structured_output(Review)

result = structured_output.invoke(
    "The hardware is a great topic to learn, right? It has many components."
)

print(result)