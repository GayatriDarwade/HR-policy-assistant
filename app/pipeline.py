from app.document_loader import load_document
from app.splitter import split_documents
from app.vector_store import (get_retriever,build_vector_store,save_vector_store,load_vector_store,vector_store_exists)
from app.llm import get_llm_model
from app.agent import create_hr_agent
from app.tools import create_tool
from app import config

def build_vector_store_for_document(file_path:str=config.VECTOR_STORE_PATH): 

    """Load + split + embed the document, 
    reusing the saved index if we have one."""
    if vector_store_exists():
        print("Found vector store on disk,loading it(fast, no re-embedding)...")
        return load_vector_store(config.VECTOR_STORE_PATH)
    print("No vector store found on disk,building it from scratch (slow, embedding the document)...")
    document=load_document(config.DATA_FILE_PATH)
    documents=split_documents(document)
    vector_store=build_vector_store(documents)
    save_vector_store(vector_store,config.VECTOR_STORE_PATH)
    return vector_store

def create_hr_agent_with_tools(file_path:str=config.VECTOR_STORE_PATH):   
    """Create a LangChain agent for HR tasks, 
    with tools for searching the HR policy document."""
    vector_store=build_vector_store_for_document(file_path)
    retriever=get_retriever(vector_store)
    search_tool=create_tool(retriever)
    llm_model=get_llm_model()
    hr_agent=create_hr_agent(llm_model,[search_tool])
    return hr_agent

def ask_hr_agent(agent, query: str):
    response = agent.invoke({
        "messages": [
            ("user", query)
        ]
    })

    answer = response["messages"][-1].content
    return answer