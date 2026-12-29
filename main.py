import os.path

from Ingestion.text_splitter import split_text
from Ingestion.pdf_loader import load_pdf
from Ingestion.text_cleaner import clean_text
from Embeddings.embedding_model import generate_embeddings
from Database.chroma_store import store_embeddings,clear_collection



pdf_files=[
    "documents/budgeting_guide.pdf",
    "documents/Financial_Statements_Part_1.pdf"
]

all_chunks = []
all_metadata = []
for file_path in pdf_files:
    chunk_1=load_pdf(file_path)
    for page_index, chunk in enumerate(chunk_1):
        clean_chunk = clean_text(chunk)
        splitting = split_text(clean_chunk)
        all_chunks.extend(splitting)
        for metadata in splitting:
            all_metadata.append({
                "source": os.path.basename(file_path),
                "page": page_index + 1
            })


print(len(all_chunks))
print(len(all_metadata))



print("Total chunks:",len(all_chunks))

for chunk in all_chunks:
    print("Individual chunk length:",len(chunk))
print("First chunk content:",all_chunks[0])

assert len(all_chunks)==len(all_metadata)
assert len(all_chunks)>0
clear_collection()
embeddings=generate_embeddings(all_chunks)
store_embeddings(all_chunks,embeddings,all_metadata)

