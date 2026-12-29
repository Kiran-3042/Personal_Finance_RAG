from Database.chroma_store import collection
from Embeddings.embedding_model import generate_embeddings
from Retrieval.reranker import rerank_documents


def retrieve_documents(query):
    query_embeddings = generate_embeddings(query)

    results = collection.query(
        query_embeddings=query_embeddings,
        n_results=3,
        include=["documents","metadatas","distances"]
    )


    retrieved_documents=results["documents"][0]
    retrieved_distances=results["distances"][0]
    retrieved_metadatas=results["metadatas"][0]

    print("Retrieved distances:", retrieved_distances)
    filtered_documents=[]
    filtered_distances=[]
    filtered_metadatas=[]
    for doc,distances,metadatas in zip(retrieved_documents,retrieved_distances,retrieved_metadatas):

        if distances<1.0:
            filtered_documents.append(doc)
            filtered_distances.append(distances)
            filtered_metadatas.append(metadatas)

    print("Filtered documents:",len(filtered_documents))
    documents=rerank_documents(query,filtered_documents,filtered_metadatas)
    print("Reranked documents:",documents)
    if not documents:
        return ([],[],[])
    scores,reranked_documents,reranked_metadata=zip(*documents)

    return list(reranked_documents),list(reranked_metadata),list(scores)


if __name__ == "__main__":
    question=input("Ask me anything:")
    retrieve_documents(question)

