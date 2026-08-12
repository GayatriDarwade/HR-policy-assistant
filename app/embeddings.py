from langchain_community.embeddings import JinaEmbeddings
from app import config

def get_embedding_model():
        """Return a Jina embeddings model. 
    Reads JINA_API_KEY from the environment."""
        embedding_model = JinaEmbeddings(
                model_name=config.EMBEDDING_MODEL_NAME,
                api_key=config.JINA_API_KEY
        )
        return embedding_model