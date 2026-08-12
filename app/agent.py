from langchain.agents import create_agent
from app import config

def create_hr_agent(llm,tools):
    """Create a LangChain agent for HR tasks."""
    agent=create_agent(
        model=llm,
        tools=tools,
        system_prompt=
        """
            You are a friendly HR assistant.
            You have access to the company's policies and procedures.
            You can answer questions about the company's policies and procedures.
            If you don't know the answer to a question, you should say "I don't know".
        """
    )
    return agent
