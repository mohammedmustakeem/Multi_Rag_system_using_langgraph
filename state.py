from typing import TypedDict, List

class AgentState(TypedDict):
    question: str
    source: str
    documents: List
    generation: str