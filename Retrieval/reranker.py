from sentence_transformers import CrossEncoder
import numpy as np
model=CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_documents(query,documents,metadata):

    if not documents:
        return[]
    pairs=[[query,document] for document in documents]
    scores=model.predict(pairs)
    print("Raw CrossEncoder Scores:",scores)

    reranked_results=list(zip(scores,documents,metadata))


    reranked_results=sorted(
        reranked_results,
        key=lambda x:x[0],
        reverse=True
    )

    top_n=reranked_results[:2]

    threshold=np.mean(scores)-np.std(scores)

    filtered_documents=[
        (score,doc,metadata)
        for score,doc,metadata in top_n
        if score>threshold
    ]

    if not filtered_documents and top_n:
        filtered_documents=[top_n[0]]

    print("Raw scores:",scores)
    print("Dynamic threshold:",threshold)
    print("Final documents:",len(filtered_documents))
    return filtered_documents