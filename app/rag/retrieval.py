
import chromadb
import ollama


EMBEDDING_MODEL = "nomic-embed-text"

DB_PATH = "chroma_db"


def retrieve_documents(question, number_of_results=3):

    client = chromadb.PersistentClient(path=DB_PATH)

    collection = client.get_collection(
        name="course_documents"
    )

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=f"search_query: {question}"
    )

    query_embedding = response["embeddings"][0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=number_of_results
    )

    documents = results["documents"][0]

    return documents
