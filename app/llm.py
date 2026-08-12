from langchain_groq import ChatGroq
from app import config

def get_llm_model():
    """Return a Groq LLM model. 
    Reads GROQ_API_KEY from the environment."""
    llm_model = ChatGroq(
        model_name=config.LLM_MODEL_NAME,
        api_key=config.GROQ_API_KEY
    )
    return llm_model