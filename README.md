# Student Support Chatbot

A CLI-based student support assistant built with **LangGraph** and local **Ollama** models. It classifies incoming student questions by intent and routes them through conditional edges to specialized handlers before formatting a final response.

## Architecture

```mermaid
flowchart TD
    Start([Student Question - CLI]) --> Classifier[Classifier Node<br/>Ollama + Qwen 2.5 1.5B]
    Classifier -->|payment| DB[Database Node<br/>SQLite Fee Records]
    Classifier -->|course| RAG[RAG Node<br/>ChromaDB + Nomic Embeddings]
    Classifier -->|api| API[API Node<br/>Service Health Check]
    Classifier -->|general| General[General Node<br/>Ollama LLM]
    DB --> Answer[Answer Node<br/>Format Final Response]
    RAG --> Answer
    API --> Answer
    General --> Answer
    Answer --> End([Final Response to Student])
```

### How the Workflow Operates
1. **Classifier Node (`app/nodes/classifier.py`):** Uses `qwen2.5:1.5b` via Ollama with structured JSON output (`temperature=0`) to categorize the question into `payment`, `course`, `api`, or `general` (defaulting safely to `general` on invalid output). It only selects the route—it does not answer the question.
2. **Specialized Worker Nodes:**
   - **Database Node (`app/nodes/database_node.py`):** Queries a local SQLite database for student fee records (e.g., `STU001`) and handles missing or unknown student IDs.
   - **RAG Node (`app/nodes/rag_node.py`):** Embeds the query with `nomic-embed-text`, retrieves matching course chunks from ChromaDB, and generates a grounded answer.
   - **API Node (`app/nodes/api_node.py`):** Performs service health checks with timeout and connection-error handling.
   - **General Node (`app/nodes/general_node.py`):** Generates a standard LLM response via Ollama for general inquiries.
3. **Answer Node (`app/nodes/answer_node.py`):** Standardizes the output retrieved from the active worker node and prepares the final response for the terminal.

## Tech Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.x | Core application logic |
| **Orchestration** | LangGraph | Stateful workflow & conditional edge routing |
| **Local LLM** | Ollama (`qwen2.5:1.5b`) | Intent classification & response generation |
| **Embeddings** | Ollama (`nomic-embed-text`) | Course document vectorization |
| **Vector Store** | ChromaDB | Similarity search for course materials |
| **Database** | SQLite | Student fee and payment status storage |
| **Interface** | Terminal / CLI | Interactive command-line chat loop |

## Project Structure

```text
student-support-chatbot/
├── app/
│   ├── __init__.py
│   ├── main.py                  # CLI entry point
│   ├── state.py                 # LangGraph ChatState definition
│   ├── graph.py                 # Graph nodes, conditional edges, and compilation
│   │
│   ├── nodes/
│   │   ├── classifier.py        # Intent classification node
│   │   ├── database_node.py     # Payment lookup node
│   │   ├── rag_node.py          # Course RAG node
│   │   ├── api_node.py          # Service health-check node
│   │   ├── general_node.py      # General LLM fallback node
│   │   └── answer_node.py       # Final response formatter
│   │
│   ├── database/
│   │   └── db.py                # SQLite connection, schema, and seed data
│   │
│   ├── rag/
│   │   ├── ingestion.py         # Chunking & ChromaDB embedding ingestion
│   │   └── retrieval.py         # Vector similarity retrieval
│   │
│   └── services/
│       └── status_api.py        # Service status check helper
│
├── data/
│   └── course_documents/        # Source text files for course RAG
│
├── tests/
│   ├── test_classifier.py       # Unit tests for intent classification
│   └── test_graph.py            # End-to-end routing tests
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup & Installation

### 1. Prerequisites
Ensure [Ollama](https://ollama.com/) is installed, running locally (`http://127.0.0.1:11434`), and has both required models pulled:
```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
```

### 2. Clone & Install Dependencies
```bash
git clone [https://github.com/](https://github.com/)<your-username>/student-support-chatbot.git
cd student-support-chatbot

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Initialize Data Layers
Seed the SQLite payment database and ingest course documents into ChromaDB before starting the chatbot:
```bash
python -m app.database.db
python -m app.rag.ingestion
```

## Usage

Start the interactive CLI chatbot from the repository root:
```bash
python -m app.main
```

### Example Queries by Route
- **Payment (`database_node`):** `"What is the fee payment status of student STU001?"`
- **Course (`rag_node`):** `"What topics are covered in the Python module?"`
- **API / Service (`api_node`):** `"Is the student portal API currently online?"`
- **General (`general_node`):** `"How do I prepare for a technical interview?"`

## Testing

Run the classifier and graph routing test suites from the project root:
```bash
python -m tests.test_classifier
python -m tests.test_graph
```

## Sprint Checklist

- [x] Project folder, virtual environment, and dependencies
- [x] `ChatState` and Ollama + Qwen classifier node
- [ ] LangGraph workflow & conditional edge compilation
- [ ] SQLite payment database & `database_node`
- [ ] ChromaDB + Nomic RAG pipeline & `rag_node`
- [ ] Service health checker & `api_node`
- [ ] `general_node` & `answer_node` formatting
- [ ] End-to-end testing (2+ prompts per category) & final push
