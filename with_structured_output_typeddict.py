from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated

load_dotenv()  # Load environment variables from .env file

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# schema definition using TypedDict

class Review(TypedDict):
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "The sentiment of the review: positive, negative, or neutral"]

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
""" 
    "Provide a brief summary and sentiment (positive, negative, neutral) for the following review: "
    "The product was excellent and exceeded my expectations!"
    "I would definitely recommend it to others. The customer service was fantastic as well."
"""

)

print(result)