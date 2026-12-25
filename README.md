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

Run the following command from the project root directory:

```bash
python -m uvicorn app.main:app --reload
```

The backend will start at:

```text
http://127.0.0.1:8000
```

### 7. Access API Documentation

FastAPI automatically generates interactive API documentation using Swagger UI.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

You can use Swagger UI to:
- Explore available API endpoints.
- Register and authenticate users.
- Upload documents.
- Extract document content.
- Ask questions about documents.
- Generate summaries.
- Evaluate retrieval performance.
- Test other available API functionalities.

### 8. Start the Streamlit Frontend

Open a new terminal while keeping the FastAPI backend running.

Activate your virtual environment and execute:

```bash
streamlit run frontend/app.py
```

The Streamlit application will open in your browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

### 9. Application Workflow

DocuMind AI follows a Retrieval-Augmented Generation (RAG) workflow to provide context-aware answers from uploaded documents.

**Document Processing Workflow**

1. User registers and logs in using JWT authentication.
2. User uploads a PDF, DOCX, or TXT document.
3. The document processor extracts its text.
4. Extracted text is cleaned and preprocessed.
5. The chunking service divides the text into smaller overlapping chunks.
6. Sentence Transformers generates vector embeddings for each chunk.
7. Embeddings and associated metadata are stored in ChromaDB.

**Question Answering Workflow**

1. User submits a natural-language question.
2. The question is converted into an embedding.
3. ChromaDB retrieves semantically similar document chunks.
4. Contextual retrieval and reranking improve the relevance of retrieved information.
5. The RAG pipeline combines the question and retrieved context.
6. Google Gemini 2.5 Flash generates an answer using the supplied context.
7. The response can be checked against retrieved context using hallucination detection.
8. Conversation history is maintained for contextual interactions.

### 10. RAG Architecture

The project implements Retrieval-Augmented Generation (RAG), which combines information retrieval with Large Language Model generation.

The RAG pipeline consists of three major stages:

**1. Retrieval**
- Converts user queries into embeddings.
- Searches ChromaDB for relevant document chunks.
- Retrieves relevant information using semantic similarity.

**2. Augmentation**
- Combines the user's question with retrieved document context.
- Prepares contextual information for the LLM.

**3. Generation**
- Sends the augmented prompt to Google Gemini.
- Generates responses based on the retrieved document information.

This approach helps provide document-grounded answers rather than relying entirely on the LLM's pre-trained knowledge.

### 11. Evaluation and Quality Checks

DocuMind AI includes evaluation components to assess retrieval quality and response reliability.

**RAG Evaluation**
- Evaluates retrieval performance using relevant keywords.
- Checks whether retrieved document chunks contain expected information.
- Helps identify retrieval quality issues.

**Hallucination Detection**
- Compares generated responses against retrieved document context.
- Helps identify unsupported information in generated answers.

**Reranking**
- Improves the ordering of retrieved document passages.
- Helps prioritize more relevant context for answer generation.

Note: These components provide evaluation and quality-checking mechanisms; they should not be interpreted as a comprehensive benchmark of LLM accuracy.

### 12. Additional Features

| Feature | Description |
|---|---|
| Document Summarization | Generates concise summaries of uploaded documents. |
| Information Extraction | Extracts useful structured information from document content. |
| Document Comparison | Identifies similarities and differences between documents. |
| Conversation History | Maintains previous conversations for users. |
| Contextual Retrieval | Improves retrieval using additional document context. |
| Reranking | Reorders retrieved passages based on relevance. |
| Hallucination Detection | Checks generated responses against retrieved context. |
| RAG Evaluation | Evaluates retrieval using relevant keywords. |

### 13. Testing

The project includes tests for important document-processing and embedding functionalities.

Run the test suite using:

```bash
pytest
```

To execute individual tests:

```bash
pytest test_chunking.py
pytest test_cleaner.py
pytest test_embeddings.py
```

### 14. Security

Security features include:

- JWT-based user authentication.
- Password hashing.
- Environment-variable-based configuration.
- User-specific document ownership.
- Database-backed user and document management.

Never expose API keys, JWT secrets, or database credentials in public repositories.

### 15. Future Enhancements

Potential improvements include:

- Advanced RAG evaluation using metrics such as Recall@K, Precision@K, MRR, and NDCG.
- Automated evaluation using frameworks such as RAGAS.
- Improved hallucination detection using LLM-based verification.
- Hybrid search combining semantic and keyword retrieval.
- Advanced reranking using cross-encoder models.
- Support for additional document formats.
- Streaming AI responses.
- Improved document visualization and chat interface.
- Docker-based deployment.
- Cloud deployment and scalable document processing.

### 16. Project Structure

Refer to the project architecture above for the complete folder and file organization.

### 17. Author

**Amara Dathri**

- GitHub: https://github.com/Dathri21
- Project: https://github.com/Dathri21/DocuMind-AI

---

**DocuMind AI – Transforming documents into searchable, intelligent knowledge using Retrieval-Augmented Generation.**
