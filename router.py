from groq_llm import llm
from state import AgentState


def router_node(state: AgentState):

    question = state["question"]

    prompt = f"""
You are a routing assistant.

Based on the user's question, decide which source should be used.

Rules:

- pdf  : Questions about uploaded PDFs, resumes, projects, reports, documents, skills, CGPA, personal information.

- wiki : General knowledge, definitions, concepts, historical facts.

- web  : Current events, latest news, live information, recent updates, stock prices, sports scores.

Question:
{question}

Reply with ONLY ONE WORD:

pdf
wiki
web
"""

    response = llm.invoke(prompt)

    source = response.content.strip().lower()

    if source not in ["pdf", "wiki", "web"]:
        source = "web"

    return {
        "source": source
    }