import os
import json
from dotenv import load_dotenv
from groq import Groq

from Retrieval.retriever import retrieve_documents
from Generation.llm import generate_answer
load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

def evaluate_generation(question,context,answer,reference_answer):

    prompt=f"""
    
    You are an AI evaluator.
    
    Evaluate the generated answer using the following criteria.
    
    Question:
    {question}
    
    Context:
    {context}
    
    Answer:
    {answer}
    
    Reference Answer:
    {reference_answer}
    
    Evaluate these three metrics:
    
    1.Faithfulness:
    Is the generated answer supported by the retrieved context?
    
    2.Answer Relevance:
    Does the generated answer address the user's question?
    
    3.Answer correctness:
    Does the generated answer match the reference answer?
    
    Give each metric a score from 1 to 5.
    
    Return ONLY valid JSON in this format:
    {{
      "faithfulness":{{
        "score":0,
        "reason":""
      }},
      "answer_relevance":{{
         "score":0,
         "reason":""
      }},
      "answer_correctness":{{
          "score":0,
          "reason":""
      }}
    }}
"""
    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        response_format={"type":"json_object"}
    )

    result=response.choices[0].message.content
    return json.loads(result)

question="How can I control my monthly spending?"

retrieved_documents,metadata,scores=retrieve_documents(question)
context="\n".join(retrieved_documents)

answer,datas=generate_answer(question)

reference_answer="""
Track your spending, create a monthly budget,
and reduce unnecessary purchases.
"""

result=evaluate_generation(
    question,
    context,
    answer,
    reference_answer
)

print("Generated Answer:",answer)
print("Evaluation Results:",result)