import os
from langchain_cohere import CohereEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedin_model = CohereEmbeddings(
    model="embed-english-v3.0",
    cohere_api_key=os.getenv("api_key")
)

