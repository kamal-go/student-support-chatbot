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
# student-support-chatbot
# student-support-chatbot
