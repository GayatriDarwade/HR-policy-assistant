from langchain_text_splitters import RecursiveCharacterTextSplitter
from app import config

def split_documents(documents):
    """Step 2: chop the document into small, searchable chunks."""
    text_splitter=RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )
    chunks = text_splitter.split_documents(documents)
    return chunks