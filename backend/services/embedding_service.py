
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def generate_embeddings(text_chunks):

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text_chunks
    )

    embeddings = [
        item.embedding for item in response.data
    ]

    return embeddings
