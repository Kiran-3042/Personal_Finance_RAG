from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLM-L6-v2")

def generate_embeddings(all_chunks):
    embeddings=model.encode(all_chunks)
    return embeddings