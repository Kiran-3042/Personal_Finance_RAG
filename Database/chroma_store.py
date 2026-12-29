import chromadb
import os


client = chromadb.PersistentClient(path="C:/Users/Kiran/PycharmProjects/Personal_Finance_RAG/chroma_db")
collection = client.get_or_create_collection(name="embeddings")

def clear_collection():
    existing_records=collection.get()

    if existing_records["ids"]:
        collection.delete(ids=existing_records["ids"])

    print("Existing collection records deleted")


def store_embeddings(all_chunks, embeddings, all_metadata):
    collection.upsert(
        ids=[str(i) for i in range(len(all_chunks))],
        documents=all_chunks,
        embeddings=embeddings.tolist(),
        metadatas=all_metadata
    )
    print("Total records stored:",collection.count())




print(os.getcwd())