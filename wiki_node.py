import wikipedia as wiki
from state import AgentState
def wiki_node(state: AgentState):

    question = state["question"]

    try:
        results = wiki.summary(question, sentences=3)
        return {"documents" :[ results]}
    except Exception as e:
        results = f"Error fetching wiki summary: {e}"
        return {"documents": ["No relevant information found on Wikipedia."]}
