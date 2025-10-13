import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_cohere import CohereEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

load_dotenv()

pdf_padth = Path(__file__).parent/"nodejs.pdf"

loader = PyPDFLoader(file_path=pdf_padth)
docs = loader.load()

text_spliter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 400
)

chunks = text_spliter.split_documents(documents=docs)

embedin_model = CohereEmbeddings(
    model="embed-english-v3.0",
    cohere_api_key=os.getenv("api_key")
)


vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedin_model,
    url="http://localhost:6333",
    collection_name="learning_rag"
)

print("indexing done....")