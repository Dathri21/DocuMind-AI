# DocuMind AI – Intelligent Document Analysis and Retrieval Platform

DocuMind AI is an AI-powered document analysis and knowledge retrieval platform built using Python, FastAPI, Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG).

It enables users to upload documents, extract information, ask questions using natural language, and obtain context-aware responses based on document content.

## Key Features

- **User Authentication:** Secure registration and login using JWT authentication.
- **Document Upload:** Upload and process PDF, DOCX, and TXT documents.
- **Text Extraction:** Extract and clean text from uploaded documents.
- **Document Chunking:** Split extracted content into smaller overlapping chunks.
- **Semantic Embeddings:** Generate vector embeddings using Sentence Transformers.
- **Vector Search:** Store and retrieve document embeddings using ChromaDB.
- **AI-Powered Chat:** Ask questions about uploaded documents using Gemini and RAG.
- **Contextual Retrieval:** Retrieve relevant document passages to improve answer quality.
- **Reranking:** Improve the relevance of retrieved content.
- **Conversation History:** Maintain and retrieve previous conversations.
- **Document Summarization:** Generate AI-powered document summaries.
- **Information Extraction:** Extract structured information from document content.
- **Document Comparison:** Compare uploaded documents.
- **RAG Evaluation:** Evaluate retrieval performance using relevant keywords.
- **Hallucination Detection:** Check generated responses against retrieved document context.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend | Streamlit |
| LLM | Google Gemini 2.5 Flash |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Relational Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Document Processing | PyMuPDF, python-docx |
| Validation | Pydantic |
| API Documentation | Swagger UI |

## Project Architecture

```text
DocuMind-AI/
│
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   ├── chat.py
│   │   ├── comparison.py
│   │   ├── conversations.py
│   │   ├── documents.py
│   │   ├── evaluation.py
│   │   ├── extraction.py
│   │   ├── hallucination.py
│   │   ├── health.py
│   │   └── summaries.py
│   │
│   ├── core/
│   │   └── security.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   ├── connection.py
│   │   ├── init_db.py
│   │   └── models.py
│   │
│   ├── schemas/
│   │   └── auth.py
│   │
│   ├── services/
│   │   ├── chunking.py
│   │   ├── comparison.py
│   │   ├── contextual_retrieval.py
│   │   ├── conversation_db.py
│   │   ├── conversation_memory.py
│   │   ├── document_processor.py
│   │   ├── embeddings.py
│   │   ├── evaluator.py
│   │   ├── hallucination_checker.py
│   │   ├── information_extractor.py
│   │   ├── rag_pipeline.py
│   │   ├── reranker.py
│   │   ├── retriever.py
│   │   ├── summarizer.py
│   │   ├── text_cleaner.py
│   │   └── vector_store.py
│   │
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── tests/
├── evaluation/
├── test_chunking.py
├── test_cleaner.py
├── test_embeddings.py
├── requirements.txt
├── project_plan.md
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-AI.git
cd DocuMind-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure the following variables:

```env
GEMINI_API_KEY=your_gemini_api_key
JWT_SECRET_KEY=your_jwt_secret
JWT_ALGORITHM=HS256
DATABASE_URL=postgresql://username:password@localhost:5432/documind
```

Replace the placeholders with your own configuration. Never commit your actual `.env` file.

### 5. Configure PostgreSQL

Install and start PostgreSQL.

Create a database named `documind` and configure the `DATABASE_URL` environment variable with your local database credentials.

Initialize the database using the project's database initialization setup.

### 6. Start the FastAPI Backend

```bash