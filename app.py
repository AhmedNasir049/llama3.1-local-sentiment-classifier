from typing import Literal
from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate


# Defines the only valid outputs
class SentimentOutput(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="Product review sentiment"
    )


# Local Llama 3.1 model running through Ollama
llm = ChatOllama(
    model="llama3.1",
    temperature=0
)


prompt = ChatPromptTemplate.from_template(
    """
    You are a sentiment classifier.

    Classify the product review.

    Rules:
    - Return only positive or negative.
    - Positive means the customer is satisfied.
    - Negative means the customer is dissatisfied.

    Review:
    {review}
    """
)


chain = prompt | llm


def analyze_sentiment(review: str):

    response = chain.invoke(
        {
            "review": review
        }
    )

    output = response.content.strip().lower()

    if "positive" in output:
        return SentimentOutput(sentiment="positive")

    if "negative" in output:
        return SentimentOutput(sentiment="negative")

    raise ValueError(f"Unexpected output: {output}")


if __name__ == "__main__":

    review = """
    The product is excellent.
    It is easy to use and I am very happy with it.
    """

    result = analyze_sentiment(review)

    print(result)
