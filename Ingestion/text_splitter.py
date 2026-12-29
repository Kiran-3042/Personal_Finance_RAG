def split_text(texts,chunk_size=500,chunk_overlap=100):



    if chunk_size<=0:
        raise ValueError("Chunk size should be greater than 0")

    if chunk_overlap<0:
        raise ValueError("Chunk overlap cannot be negative")

    if chunk_overlap>=chunk_size:
        raise ValueError("Chunk overlap should be less than chunk size")



    chunks=[]
    start=0

    while start<len(texts):
        end=start+chunk_size
        chunk=texts[start:end]
        chunks.append(chunk)
        start+=chunk_size-chunk_overlap

        if end>=len(texts):
            break
    return chunks