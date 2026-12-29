import pymupdf
import os
def load_pdf(file_path):
    doc=pymupdf.open(file_path)

    print(f"Total pages: {len(doc)}")

    texts=[]

    for page in doc:
        extract=page.get_text()
        texts.append(extract)

    return texts