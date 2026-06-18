import os
from dotenv import load_dotenv
from tavily import TavilyClient
from state import AgentState
load_dotenv()
client=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
def web_node(state:AgentState):
    question=state["question"]
    response=client.search(
        query=question,
        max_results=3
    )
    docs=[]
    for results in response["results"]:
        docs.append(results["content"])
    return {
        "documents": docs
    }
