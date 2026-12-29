import os
from dotenv import load_dotenv
from groq import Groq
from Generation.prompt import SYSTEM_PROMPT
from Retrieval.retriever import retrieve_documents

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(query):
    retrieved_documents, metadata,scores = retrieve_documents(query)
    print("CrossEncoder Scores:",scores)
    if not retrieved_documents or not metadata:
        return "No relevant information found in the provided documents.",{}
    datas = {}
    for metadatas in metadata:
        source = metadatas["source"]
        page = metadatas["page"]

        if source in datas:
            if page not in datas[source]:
                datas[source].append(page)
        else:
            datas[source] = [page]
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": f"""

                User Question:
                {query}

                Retrieved Documents:
                {retrieved_documents}

                Metadatas:
                {datas}


    """
            }
        ]
    )

    answer = response.choices[0].message.content

    return answer, datas