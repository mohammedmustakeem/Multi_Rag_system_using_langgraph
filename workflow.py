from langgraph.graph import StateGraph, START, END
from state import AgentState
from router import router_node
from pdf_node import pdf_node
from wiki_node import wiki_node
from web_node import web_node
from generate_node import generate_node

graph = StateGraph(AgentState)
graph.add_node("router", router_node)
graph.add_node("pdf", pdf_node)
graph.add_node("wiki", wiki_node)
graph.add_node("web", web_node)
graph.add_node("generate", generate_node)




graph.add_edge(START, "router")



graph.add_conditional_edges(
    "router",
    lambda state: state["source"],
    {
        "pdf": "pdf",
        "wiki": "wiki",
        "web": "web",
    },
)



graph.add_edge("pdf", "generate")
graph.add_edge("wiki", "generate")
graph.add_edge("web", "generate")




graph.add_edge("generate", END)


app = graph.compile()