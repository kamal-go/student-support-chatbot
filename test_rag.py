from app.rag.retrieval import retrieve_documents

question = "What libraries are taught in the course?"

results = retrieve_documents(question)

for index, document in enumerate(results, start=1):
    print(f"\nDocument {index}:")
    print(document)