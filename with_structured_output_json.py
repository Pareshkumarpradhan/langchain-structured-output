from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated

load_dotenv()  # Load environment variables from .env file

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# schema 
json_schema = {
    "title": "Review",
    "type": "object",
    "properties": {
        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },
        "sentiment": {
            "type": "string",
            "description": "The sentiment of the review: positive, negative, or neutral"
        }
    },
    "required": ["summary", "sentiment"]
}


structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke(
""" 
    "Provide a brief summary and sentiment (positive, negative, neutral) for the following review: "
    "The product was excellent and exceeded my expectations!"
    "I would definitely recommend it to others. The customer service was fantastic as well."
"""

)

print(result)