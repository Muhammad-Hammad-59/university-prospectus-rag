import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from src.config import DB_DIR, HF_TOKEN


def get_embeddings():
    return HuggingFaceEndpointEmbeddings(
        model="sentence-transformers/all-MiniLM-L6-v2",
        huggingfacehub_api_token=HF_TOKEN,
    )


def load_or_create_vectorstore(docs=None):
    embeddings = get_embeddings()
    if os.path.exists(DB_DIR) and len(os.listdir(DB_DIR)) > 0 :
        print("Loading existing vectorstore from disk...")
        print(f"DB_DIR: {os.path.exists(DB_DIR)}")
        return Chroma(
            persist_directory=DB_DIR,
            embedding_function=embeddings,
        )
    
    print(f"DB_DIR: {os.path.exists(DB_DIR)}")
    return Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=DB_DIR,
    )
