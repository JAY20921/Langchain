from typing import List, Optional
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
load_dotenv()

model = ChatGroq(model_name="llama-3.3-70b-versatile")
class Review(BaseModel):
    key_themes: List[str] = Field(description="Write the key themes in the review")
    summary: str = Field(description="Summary of the review")
    sentiment: str = Field(description="Sentiment of the review")
    pros: Optional[List[str]] = Field(default=None,description="List the pros of the topic")
    cons: Optional[List[str]] = Field(default=None, description="List the cons of the topic")
    recomondation : Optional[str] = Field(default=None, description="Recommendation of the topic")
    reasoning : Optional[str] = Field(default=None, description="Reasoning behind the recommendation")

structured_output = model.with_structured_output(Review)

result = structured_output.invoke(
    "IAS in India is a very prestigious examination. Many people prepare for it and get a high paying job"
)

print(result)