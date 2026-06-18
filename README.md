# Multi-RAG System using LangGraph
A Multi-RAG (Retrieval-Augmented Generation) system that intelligently routes user queries to the most appropriate knowledge source using LangGraph. Depending on the question, the system retrieves information from uploaded PDF documents, Wikipedia, or live web search before generating an accurate, context-aware response using a Large Language Model.

---

## Features

- Intelligent query routing using LangGraph
- PDF-based Question Answering
- Wikipedia search integration
- Live web search using Tavily
- Context-aware answer generation
- Semantic search with HuggingFace Embeddings
- Chroma Vector Database for document retrieval
- Google-style modular architecture
- Interactive Streamlit user interface

---

## Architecture

```
                   User Question
                         |
                         v
                  LangGraph Router
                  /      |       \
                 /       |        \
              PDF     Wikipedia     Web
               |          |          |
               +----------+----------+
                          |
                          v
                  Context Generation
                          |
                          v
                      Groq LLM
                          |
                          v
                    Final Response
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | LangGraph |
| LLM | Groq (Llama 3.3 70B) |
| Embeddings | HuggingFace all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| PDF Loader | PyPDFLoader |
| Web Search | Tavily API |
| Knowledge Base | Wikipedia |
| Frontend | Streamlit |
| Language | Python |

---

## Project Structure

```
Multi_Rag_System_Using_LangGraph/
│
├── main.py
├── workflow.py
├── Router.py
├── State.py
├── Ingest.py
├── retrievers.py
├── groq_llm.py
├── pdf_node.py
├── wiki_node.py
├── web_node.py
├── generate_node.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Multi_Rag_System_Using_LangGraph.git

cd Multi_Rag_System_Using_LangGraph
```

### Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key
```

---

## Run the Application

```bash
streamlit run main.py
```

---

## Workflow

1. Upload a PDF document.
2. The document is split into semantic chunks.
3. Chunks are converted into embeddings.
4. Embeddings are stored in ChromaDB.
5. User asks a question.
6. LangGraph Router decides whether the query belongs to:
   - PDF
   - Wikipedia
   - Live Web Search
7. The relevant source retrieves context.
8. Groq LLM generates the final answer.
9. Response is displayed in Streamlit.

---

## Example Questions

### PDF

- Summarize this document.
- What skills are mentioned in this resume?
- What is the candidate's CGPA?

### Wikipedia

- Who is Alan Turing?
- Explain Reinforcement Learning.

### Web

- Latest AI news.
- Current Bitcoin price.
- Today's IPL score.

---

## Future Improvements

- Multi-PDF support
- Chat history and memory
- Source citations
- Hybrid Search (BM25 + Vector)
- Authentication
- Docker Support
- Cloud Deployment
- Image and Table Understanding

---

## Skills Demonstrated

- LangGraph
- LangChain
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Semantic Search
- Vector Databases
- HuggingFace Embeddings
- ChromaDB
- Streamlit
- Groq API
- Tavily Search
- Python

---

## Author

**Mohammed Mustakeem**

B.Tech in Artificial Intelligence & Machine Learning

University of Engineering and Management, Jaipur

GitHub: https://github.com/mohammedmustakeem

LinkedIn: www.linkedin.com/in/mohammed-mustakeem-01229228b

---

## License

This project is intended for learning, research, and portfolio purposes.
