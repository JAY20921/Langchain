from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model_name="llama-3.3-70b-versatile")

review_schema = {
    "title": "Review",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Write the key themes in the review"
        },
        "summary": {
            "type": "string",
            "description": "Summary of the review"
        },
        "sentiment": {
            "type": "string",
            "description": "Sentiment of the review"
        },
        "pros": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List the pros of the topic"
        },
        "cons": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List the cons of the topic"
        },
        "recommendation": {
            "type": "string",
            "description": "Recommendation of the topic"
        },
        "reasoning": {
            "type": "string",
            "description": "Reasoning behind the recommendation"
        }
    },
    "required": [
        "key_themes",
        "summary",
        "sentiment"
    ]
}

structured_model = model.with_structured_output(review_schema)

result = structured_model.invoke(
    "IAS in India is a very prestigious examination. Many people prepare for it and get a high paying job."
)

print(result)
