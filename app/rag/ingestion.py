
import chromadb
import ollama

from pathlib import Path


EMBEDDING_MODEL = "nomic-embed-text"

DOCUMENT_PATH = Path(
    "data/course_documents/course_guide.txt"
)

DB_PATH = "chroma_db"


def load_document():

    with open(DOCUMENT_PATH, "r", encoding="utf-8") as file:
        return file.read()


def split_into_chunks(text):

    chunks = [
        chunk.strip()
        for chunk in text.split("\n\n")
        if chunk.strip()
    ]

    return chunks


def generate_embeddings(chunks):

    prefixed_chunks = [
        f"search_document: {chunk}"
        for chunk in chunks
    ]

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=prefixed_chunks
    )

    return response["embeddings"]


def store_in_chromadb(chunks, embeddings):

    client = chromadb.PersistentClient(path=DB_PATH)

    collection = client.get_or_create_collection(
        name="course_documents"
    )

    collection.upsert(
        ids=[f"course_{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings,
        metadatas=[
            {"source": "course_guide.txt"}
            for _ in chunks
        ]
    )

    print(f"Stored {len(chunks)} chunks in ChromaDB.")


def ingest_documents():

    text = load_document()

    chunks = split_into_chunks(text)

    embeddings = generate_embeddings(chunks)

    store_in_chromadb(chunks, embeddings)


if __name__ == "__main__":
    ingest_documents()
