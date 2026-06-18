from groq_llm import llm
from state import AgentState


def generate_node(state: AgentState):

    question = state["question"]

    documents = state["documents"]

    context = "\n\n".join(
        [
            doc.page_content if hasattr(doc, "page_content") else str(doc)
            for doc in documents
        ]
    )

    prompt = f"""
You are a helpful AI assistant.

Answer the user's question ONLY using the context provided below.

If the answer is not present in the context, reply:

"I could not find this information."

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return {
        "generation": response.content
    }