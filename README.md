# 💰 Personal Finance AI Assistant using RAG

An AI-powered Personal Finance Assistant that uses Retrieval-Augmented Generation (RAG) to answer financial questions based on provided financial documents.

The application retrieves relevant information from PDF documents and generates context-aware responses using a Large Language Model (LLM). It helps users understand financial topics while reducing unsupported or hallucinated answers.

## 🚀 Features

- **PDF Document Ingestion:** Extracts and processes text from financial PDF documents.
- **Text Chunking:** Splits documents into smaller chunks for efficient retrieval.
- **Semantic Search:** Uses Sentence Transformers to generate embeddings for document retrieval.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Hybrid Search:** Combines different retrieval approaches to improve relevant document retrieval.
- **Reranking:** Uses a Cross-Encoder model to improve the relevance of retrieved documents.
- **LLM Integration:** Uses Groq API for generating natural-language responses.
- **Source Citations:** Displays the source PDF and page numbers used to generate answers.
- **Hallucination Reduction:** Generates answers using retrieved document context and provides a fallback when relevant information is unavailable.
- **Evaluation:** Includes retrieval and generation evaluation metrics.
- **REST API:** Uses FastAPI to expose the RAG pipeline.
- **Interactive Interface:** Uses Streamlit to provide a chatbot experience.

## 🏗️ Architecture

```text
                Financial PDF Documents
                         |
                         v
                  PDF Extraction
                         |
                         v
                   Text Cleaning
                         |
                         v
                    Text Splitting
                         |
                         v
                 Embedding Generation
                         |
                         v
                    ChromaDB
                         |
                         v
                  Document Retrieval
                         |
                         v
                      Reranking
                         |
                         v
                  Relevant Context
                         |
                         v
                    Groq LLM
                         |
                         v
                 Generated Answer
                         |
                         v
                Streamlit Chat Interface
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| ChromaDB | Vector database |
| Sentence Transformers | Text embedding generation |
| Cross-Encoder | Document reranking |
| Groq API | LLM integration |
| FastAPI | Backend REST API |
| Streamlit | Frontend interface |
| Scikit-learn | Evaluation metrics |
| PyMuPDF | PDF text extraction |

## 📁 Project Structure

```text
Personal_Finance_RAG/
│
├── API/
│   └── routes.py
│
├── Database/
│   └── chroma_store.py
│
├── Embeddings/
│   └── embedding_model.py
│
├── Evaluator/
│   ├── generation_evaluator.py
│   └── retrieval_evaluator.py
│
├── Frontend/
│   └── app.py
│
├── Generation/
│   ├── llm.py
│   └── prompt.py
│
├── Ingestion/
│   ├── pdf_loader.py
│   ├── text_cleaner.py
│   └── text_splitter.py
│
├── Retrieval/
│   ├── hybrid_search.py
│   ├── reranker.py
│   └── retriever.py
│
├── documents/
│   ├── budgeting_guide.pdf
│   └── Financial_Statements_Part_1.pdf
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kiran-3042/Personal_Finance_RAG.git
```

### 2. Navigate to the Project Directory

```bash
cd Personal_Finance_RAG
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and add your Groq API key.

```env
GROQ_API_KEY=your_groq_api_key
```

Use the exact environment variable name expected by your application code.

**Important:** Never upload your `.env` file or expose your API key publicly.

## ▶️ Running the Application

The application consists of a FastAPI backend and a Streamlit frontend.

### Start the FastAPI Backend

Open the first terminal:

```bash
uvicorn API.routes:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Start the Streamlit Frontend

Open a second terminal:

```bash
streamlit run Frontend/app.py
```

The Streamlit interface will open in your browser.

## 📊 Evaluation

The project includes two evaluation components.

**Retrieval Evaluation**
- Precision@K
- Recall@K
- Mean Reciprocal Rank (MRR)

**Generation Evaluation**
- Faithfulness
- Answer Relevance
- Answer Correctness

These metrics help assess retrieval quality and the reliability of generated answers.

## 🔒 Limitations

- Responses depend on the information available in the uploaded financial documents.
- The assistant does not replace professional financial advice.
- Answer quality depends on document quality, retrieval relevance and LLM performance.
- A Groq API key is required for LLM-based generation.

## 👨‍💻 Author

**Kiran Kumar Singh**

GitHub: https://github.com/Kiran-3042

---

⭐ If you find this project interesting, consider giving the repository a star!
