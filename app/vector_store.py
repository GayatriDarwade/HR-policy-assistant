from langchain_community.vectorstores import FAISS
from app import config
from app.embeddings import get_embedding_model  
import os

def build_vector_store(chunks):
    """Create a FAISS vectorstore from the given documents and embedding model."""
    vectorstore = FAISS.from_documents(chunks, get_embedding_model())
    return vectorstore

def save_vector_store(vectorstore, path:str=config.VECTOR_STORE_PATH):
    """Save the FAISS vectorstore to disk."""
    vectorstore.save_local(path)


def load_vector_store(path:str=config.VECTOR_STORE_PATH):
    """Load the FAISS vectorstore from disk."""
    vectorstore = FAISS.load_local(path, get_embedding_model(),allow_dangerous_deserialization=True)
    return vectorstore

def vector_store_exists(path:str=config.VECTOR_STORE_PATH)->bool:
    """Check if the FAISS vectorstore exists on disk."""
    return os.path.exists(os.path.join(path, "index.faiss")) 

def get_retriever(chunks):
    if vector_store_exists():
        vectorstore = load_vector_store()
    else:
        vectorstore = build_vector_store(chunks)

    return vectorstore.as_retriever(search_kwargs={"k": config.TOP_K_RESULTS})