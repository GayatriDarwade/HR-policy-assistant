from langchain.tools import tool


def create_tool(retriever):
    """Return a @tool function that searches the HRpolicy document"""
    @tool
    def search_hr_policy(query:str)->str:
        """Search the HR policy document for relevant information."""
        context=retriever.invoke(query)
        return "\n\n".join([doc.page_content for doc in context])
    return search_hr_policy

    
