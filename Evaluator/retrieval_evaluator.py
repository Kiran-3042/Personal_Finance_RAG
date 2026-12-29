from Retrieval.retriever import retrieve_documents

query="How can I create a monthly budget?"

retrieved_documents,metadata,scores=retrieve_documents(query)

print("Retrieved Documents:",retrieved_documents)
for doc in retrieved_documents:
    print(doc)



def precision_at_k(retrieved_documents,relevant_documents,k):
    retrieved=retrieved_documents[:k]

    relevant_count=sum(
        1 for doc in retrieved
        if doc in relevant_documents
    )

    return relevant_count/len(retrieved)

def recall_at_k(retrieved_documents,relevant_documents,k):
    retrieved=retrieved_documents[:k]

    relevant_count=sum(
        1 for doc in retrieved
        if doc in relevant_documents
    )

    if not relevant_documents:
        return 0

    return relevant_count/len(relevant_documents)

def mean_reciprocal_rank(retrieved_documents,relevant_documents):
    for rank,doc in enumerate(retrieved_documents,start=1):
        if doc in relevant_documents:
            return 1/rank
    return 0

relevant_documents=[
    retrieved_documents[0]
]

print("Precision@2:",precision_at_k(retrieved_documents,relevant_documents,2))
print("Recall@2:",recall_at_k(retrieved_documents,relevant_documents,2))
print("MRR:",mean_reciprocal_rank(retrieved_documents,relevant_documents))

