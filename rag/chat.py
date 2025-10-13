import os
import cohere
from langchain_cohere import CohereEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv


load_dotenv()



# conceted to embeding model
embedin_model = CohereEmbeddings(
    model="embed-english-v3.0",
    cohere_api_key=os.getenv("api_key")
)

# made connection of the emebding model with the vector db
vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="learning_rag",
    embedding=embedin_model
)

# take user input
user_query = input("Ask me anything about node js ⭐️:")

search_results = vector_db.similarity_search(query=user_query)

context = "\n\n\n".join([f"Page Content: {result.page_content}\nPage Number: {result.metadata['page_label']}\nFile Location: {result.metadata['source']}" for result in search_results])


SYSTEM_PROMPT = f"""
#  You are a helpfull AI Assistant who answeres user query based on the available context retrieved from a PDF file along with page_contents and page number.

#  You should only ans the user based on the following context and navigate the user to open the right page number to know more.

#  Context:
#  {context}
# """

cohere_client = cohere.ClientV2(os.getenv("api_key"))
response = cohere_client.chat(
    model="command-a-03-2025", 
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role":"user" , "content":user_query}
    ]
)


# Extract and format CoHere response
text_output = ""

# The response message content is usually a list of TextAssistantMessageResponseContentItem objects
for item in response.message.content:
    if item.type == "text":  # only get text items
        text_output += item.text

# Print nicely
print(text_output)