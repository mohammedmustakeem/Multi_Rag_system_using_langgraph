from retrievers import get_pdf_retriever
from state import AgentState

retriever = get_pdf_retriever()

def pdf_node(state: AgentState):

    docs = retriever.invoke(
        state["question"]
    )

    return {
        "documents": docs
    }