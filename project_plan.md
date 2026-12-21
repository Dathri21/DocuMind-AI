# DocuMind AI
## Advanced Intelligent Document Analysis and Retrieval Platform

### 1. Project Overview

DocuMind AI is an intelligent document analysis platform developed using Python, FastAPI, Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG).

The application allows users to upload documents, ask questions, generate summaries, extract information, and compare multiple documents.

### 2. Problem Statement

Organizations maintain large numbers of documents containing important information. Finding specific information manually is time-consuming.

DocuMind AI aims to simplify document analysis by providing intelligent search and question-answering capabilities.

### 3. Project Objectives

- Upload PDF, DOCX, and TXT documents.
- Extract and process document content.
- Divide documents into meaningful text chunks.
- Generate text embeddings.
- Store embeddings in ChromaDB.
- Retrieve relevant information using semantic search.
- Generate answers using an LLM and RAG.
- Provide answers with source citations.
- Summarize and compare documents.
- Extract structured information.
- Maintain conversation history.
- Evaluate retrieval and answer quality.

### 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| LLM | OpenAI API |
| RAG Framework | LangChain |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Relational Database | PostgreSQL |
| ORM | SQLAlchemy |
| Document Processing | PyMuPDF, python-docx |
| Frontend | Streamlit |
| Testing | Pytest, HTTPX |
| Deployment | Docker |

### 5. Main Application Modules

1. Document Upload and Processing
2. Text Extraction and Preprocessing
3. Text Chunking
4. Embedding Generation
5. Vector Storage
6. Semantic and Hybrid Search
7. RAG Question Answering
8. Document Summarization
9. Document Comparison
10. Structured Information Extraction
11. Conversation Memory
12. RAG Evaluation
13. Authentication and Security

### 6. System Architecture

The application consists of five primary layers:

1. Frontend Layer – Streamlit interface.
2. Backend Layer – FastAPI application and APIs.
3. Document Processing Layer – Extraction, cleaning, and chunking.
4. Retrieval Layer – Embeddings, vector storage, search, and reranking.
5. LLM Layer – Answer generation, summarization, and comparison.

PostgreSQL maintains application records, while ChromaDB manages vector-based retrieval.

## System Architecture

### Document Upload Workflow

1. User uploads a PDF, DOCX, or TXT document.
2. FastAPI receives and validates the uploaded file.
3. The document processor extracts its text.
4. Text preprocessing cleans the extracted content.
5. The chunking module divides text into smaller sections.
6. Sentence Transformers generates embeddings.
7. ChromaDB stores the document chunks, embeddings, and metadata.

### Question Answering Workflow

1. User submits a question.
2. The embedding model converts the question into a vector.
3. The retriever searches ChromaDB for relevant document chunks.
4. The reranker improves the relevance of retrieved chunks.
5. The RAG pipeline constructs the context and prompt.
6. The OpenAI API generates an answer using the retrieved context.
7. The application returns the answer with source citations.

### Main Architecture Layers

1. Frontend – Streamlit
2. Backend – FastAPI
3. Document Processing – PyMuPDF, python-docx and text processing
4. Retrieval System – Sentence Transformers, ChromaDB and reranking
5. LLM Layer – OpenAI API and LangChain

### 7. Expected Outcome

A fully functional, tested, and deployed AI-powered document intelligence application that provides document-grounded answers, summaries, comparisons, and information extraction.


## Functional Requirements

1. User registration and login.
2. Upload PDF, DOCX and TXT documents.
3. Validate uploaded files.
4. Extract text and document metadata.
5. Clean and preprocess extracted text.
6. Implement multiple text chunking strategies.
7. Generate embeddings using Sentence Transformers.
8. Store and retrieve document vectors using ChromaDB.
9. Implement semantic and hybrid search.
10. Answer questions using an LLM and RAG.
11. Display answers with source citations.
12. Generate document summaries.
13. Compare multiple documents.
14. Extract structured information.
15. Maintain conversation context.
16. Evaluate retrieval and answer quality.

## Non-Functional Requirements

1. Security: Protect user accounts and document access.
2. Reliability: Handle invalid files and API failures safely.
3. Performance: Keep document processing and retrieval efficient.
4. Scalability: Design modular components that can be extended.
5. Maintainability: Use a clean and organized project structure.
6. Accuracy: Ground generated answers in retrieved document content.
7. Testability: Verify functionality using automated tests.


## Technology Stack and Responsibilities

- Python: Main programming language
- FastAPI: Backend API development
- LangChain: RAG workflow integration
- OpenAI API: LLM response generation
- Sentence Transformers: Text embeddings
- ChromaDB: Vector storage and similarity search
- PostgreSQL: Structured application data
- SQLAlchemy: Database ORM
- PyMuPDF: PDF text extraction
- python-docx: DOCX text extraction
- Pydantic: Data validation
- Streamlit: Frontend
- Pytest: Automated testing
- Docker: Application containerization
- Git/GitHub: Version control

## Acceptance Criteria

### Document Upload
- Support PDF, DOCX and TXT files.
- Reject unsupported file formats.
- Handle empty documents.
- Store document metadata.
- Support multiple document uploads.

### Question Answering
- Retrieve relevant document chunks.
- Generate answers using retrieved context.
- Provide source citations where available.
- Handle questions without sufficient document context.

### Document Analysis
- Generate document summaries.
- Compare multiple documents.
- Extract requested information.
- Identify conflicting statements where supported by the source documents.