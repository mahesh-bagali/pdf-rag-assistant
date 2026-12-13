# PDF RAG Assistant

An AI-powered document question-answering application that allows users to upload PDF documents and ask questions about their content.

Built using **Python, FastAPI, LangChain, Google Gemini, PostgreSQL, pgvector, and Streamlit**.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document content and generate answers grounded in the uploaded PDFs.

## Live Demo

- **Frontend Application:** https://smart-pdf-rag.streamlit.app/
- **Backend API Documentation:** https://pdf-rag-assistant-4a95.onrender.com/docs
- **Source Code:** https://github.com/mahesh-bagali/pdf-rag-assistant

## Features

### Document Management
- Upload PDF documents.
- Extract text from uploaded documents.
- Process and split documents into smaller chunks.
- Store documents using Supabase Storage.
- Manage documents associated with individual users.

### Retrieval-Augmented Generation
- Generate vector embeddings for document chunks.
- Perform semantic similarity search.
- Retrieve relevant document context.
- Generate context-grounded answers using Google Gemini.
- Display source citations with answers.

### Authentication and Security
- Google OAuth authentication.
- JWT-based authentication.
- User-specific document access.
- Protected backend endpoints.

### Conversation Management
- Maintain chat history.
- Create conversations.
- Retrieve previous conversations.
- Retrieve individual conversation details.
- Delete conversations.

### Backend and Deployment
- FastAPI REST API.
- PostgreSQL with pgvector.
- LangChain document processing.
- FastEmbed for local embedding generation.
- Streamlit user interface.
- Automated backend testing.
- Cloud deployment.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| RAG Framework | LangChain |
| LLM | Google Gemini |
| Embeddings | FastEmbed |
| Embedding Model | all-MiniLM-L6-v2 |
| Database | PostgreSQL |
| Vector Search | pgvector |
| Storage | Supabase Storage |
| Authentication | Google OAuth, JWT |
| Testing | Pytest |
| Deployment | Render, Streamlit Cloud |

## How RAG Works

```text
         PDF Upload
              |
              v
        PDF Processing
              |
              v
         Text Extraction
              |
              v
         Text Chunking
              |
              v
       Embedding Generation
              |
              v
      PostgreSQL + pgvector
              |
              |
        User Question
              |
              v
       Question Embedding
              |
              v
       Semantic Retrieval
              |
              v
      Relevant Document Chunks
              |
              v
       Google Gemini
              |
              v
      Context-Grounded Answer
              |
              v
        Source Citations
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mahesh-bagali/pdf-rag-assistant.git
cd pdf-rag-assistant
```

### 2. Create a virtual environment

Python 3.12 is recommended for the development environment.

Windows:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file and configure the required application settings.

These include the credentials and connection details for:

- PostgreSQL database.
- Supabase project and storage.
- Google Gemini API.
- Google OAuth.
- JWT authentication.

Use the exact variable names expected by the application. Never commit your `.env` file or expose API keys.

### 5. Run the backend

Start the FastAPI application using the entry point configured in the project.

For the standard FastAPI entry point:

```bash
uvicorn main:app --reload
```

Backend documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the frontend

Start the Streamlit frontend using its configured application entry point:

```bash
streamlit run app.py
```

## Testing

Run the backend automated tests:

```bash
pytest
```

## What I Learned

- Understanding Retrieval-Augmented Generation architecture.
- Processing PDF documents and extracting text.
- Implementing document chunking and embeddings.
- Performing semantic vector search.
- Integrating LangChain with Google Gemini.
- Working with PostgreSQL and pgvector.
- Implementing Google OAuth and JWT authentication.
- Managing user-specific documents and conversations.
- Building and deploying a full-stack document AI application.

## Author

**Mahesh Bagali**

- Portfolio: https://mahesh-bagali.github.io/
- GitHub: https://github.com/mahesh-bagali
- LinkedIn: https://www.linkedin.com/in/mahesh-bagali/
- Email: mahesh.bagali.dev@gmail.com

---

*Built with Python, FastAPI, and Retrieval-Augmented Generation.*
