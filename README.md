# PDF RAG Assistant

A full-stack **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDF documents and ask questions about their contents using AI.

Built with **Python, FastAPI, LangChain, FastEmbed, Google Gemini, PostgreSQL, pgvector, and Streamlit**.

## Live Demo

| Resource | Link |
|---|---|
| Frontend | [PDF RAG Assistant](https://smart-pdf-rag.streamlit.app/) |
| Backend API | [FastAPI Backend](https://pdf-rag-assistant-4a95.onrender.com) |
| API Documentation | [Swagger UI](https://pdf-rag-assistant-4a95.onrender.com/docs) |
| GitHub | [Source Code](https://github.com/mahesh-bagali/pdf-rag-assistant) |

## Key Features

- **PDF Processing:** Upload PDFs and automatically extract and split their content into chunks.
- **Semantic Search:** Retrieve relevant information using vector similarity search.
- **AI Question Answering:** Generate contextual answers using Google Gemini.
- **Fast Embeddings:** Generate 384-dimensional embeddings using FastEmbed and ONNX Runtime.
- **Source Citations:** Display PDF filenames and page numbers with answers.
- **Authentication:** User registration, email/password login, Google OAuth, and JWT authentication.
- **User Data Isolation:** Restrict document retrieval and conversations to the authenticated user.
- **Conversation Management:** Create, retrieve, and delete chat conversations.
- **Cloud Storage:** Store uploaded PDF documents using Supabase Storage.
- **Persistent Database:** Store application data and embeddings in PostgreSQL with pgvector.
- **API Testing:** Automated tests using Pytest and HTTPX.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python 3.12 |
| Backend | FastAPI |
| AI Framework | LangChain |
| LLM | Google Gemini |
| Embeddings | FastEmbed, ONNX Runtime |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Database | PostgreSQL, Supabase |
| Vector Search | pgvector, LanceDB |
| ORM | SQLModel, SQLAlchemy |
| Authentication | JWT, Google OAuth |
| File Storage | Supabase Storage |
| Frontend | Streamlit |
| Deployment | Render, Streamlit Community Cloud |
| Containerization | Docker, Docker Compose |
| Testing | Pytest, HTTPX |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[JWT / Google OAuth]

    C --> E[PDF Ingestion]
    E --> F[Text Extraction]
    F --> G[Text Chunking]
    G --> H[FastEmbed]
    H --> I[384-Dimensional Vectors]
    I --> J[(PostgreSQL + pgvector)]
    E --> K[Supabase Storage]

    C --> L[RAG Retrieval]
    L --> M[FastEmbed Query Embedding]
    M --> J
    J --> N[Relevant Document Chunks]
    N --> O[Google Gemini]
    O --> P[Answer + Source Citations]
    P --> B
```

## How It Works

### 1. PDF Ingestion Pipeline

1. User uploads a PDF document.
2. The backend extracts text from the PDF.
3. RecursiveCharacterTextSplitter divides the text into smaller chunks.
4. FastEmbed generates 384-dimensional vector embeddings.
5. Original PDF files are stored in Supabase Storage.
6. Chunks, metadata, user IDs, and embeddings are stored in PostgreSQL using pgvector.

### 2. RAG Question Answering

1. User submits a question through the Streamlit frontend.
2. FastEmbed converts the question into a vector embedding.
3. PostgreSQL with pgvector performs semantic similarity search.
4. Relevant document chunks are retrieved for the authenticated user.
5. Retrieved context is passed to Google Gemini.
6. Gemini generates an answer based on the retrieved information.
7. The response includes source filenames and page numbers.

### 3. Authentication and Security

- User registration and email/password authentication.
- Google OAuth authentication.
- JWT-based authorization for protected API endpoints.
- User-specific document retrieval.
- Conversation ownership validation.
- Environment variables for sensitive credentials.

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Get current user |
| POST | `/auth/google` | Google authentication |

### Documents

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload and process PDF |
| GET | `/documents` | Retrieve uploaded documents |

### Questions

| Method | Endpoint | Description |
|---|---|---|
| POST | `/questions/ask` | Ask questions about uploaded PDFs |

### Conversations

| Method | Endpoint | Description |
|---|---|---|
| GET | `/conversations` | Retrieve all conversations |
| GET | `/conversations/{conversation_id}` | Retrieve a conversation |
| DELETE | `/conversations/{conversation_id}` | Delete a conversation |

See the [interactive API documentation](https://pdf-rag-assistant-4a95.onrender.com/docs) for request and response schemas.

## Project Structure

```text
pdf-rag-assistant/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py
│   │       ├── documents.py
│   │       ├── questions.py
│   │       └── conversations.py
│   │
│   ├── database/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── auth_dependencies.py
│   │   ├── ingestion_service.py
│   │   └── rag_service.py
│   │
│   ├── embeddings.py
│   ├── main.py
│   └── schemas.py
│
├── tests/
├── frontend.py
├── generation.py
├── ingestion_pipeline.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Local Installation

### Prerequisites

- Python 3.12
- Git
- Google Gemini API key
- Supabase project for cloud database and storage

### 1. Clone the repository

```bash
git clone https://github.com/mahesh-bagali/pdf-rag-assistant.git
cd pdf-rag-assistant
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv312
.\.venv312\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key

AUTH_SECRET_KEY=your_jwt_secret
ACCESS_TOKEN_EXPIRE_MINUTES=30

GOOGLE_CLIENT_ID=your_google_client_id

DATABASE_URL=your_database_url

SUPABASE_URL=your_supabase_url
SUPABASE_SERVICE_ROLE_KEY=your_supabase_service_role_key
```

Use your own credentials. Never commit `.env` or expose API keys and service-role keys.

### 5. Start the FastAPI backend

```powershell
python -m uvicorn app.main:app --reload --port 8002
```

API:

```text
http://127.0.0.1:8002
```

Swagger documentation:

```text
http://127.0.0.1:8002/docs
```

### 6. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```powershell
streamlit run frontend.py
```

## Docker

Build and start the backend:

```bash
docker compose up --build
```

Stop the containers:

```bash
docker compose down
```

Configure the required environment variables before starting the application.

## Database Design

The application uses SQLModel and SQLAlchemy for relational database operations.

**Main relational tables:**

- `users` – User account information.
- `uploaded_documents` – Uploaded PDF metadata.
- `conversations` – Chat conversation records.
- `messages` – User questions and AI responses.

**Vector storage:**

- `pdf_chunks` – Document chunks, metadata, user IDs, and 384-dimensional embeddings.

The PostgreSQL `match_pdf_chunks` function performs similarity search with user-specific filtering.

## Testing

Run the automated test suite:

```powershell
python -m pytest -v
```

The project has previously passed **19 automated tests** in the local test suite.

## Deployment

| Component | Platform |
|---|---|
| Backend API | Render |
| Frontend | Streamlit Community Cloud |
| Database | Supabase PostgreSQL |
| Vector Search | pgvector |
| PDF Storage | Supabase Storage |

The deployed API includes health checks, authentication, PDF processing, question answering, and conversation management.

## Future Improvements

- Background processing for large PDF uploads.
- Improved upload progress tracking.
- Advanced document retrieval and reranking.
- Complete document deletion and storage cleanup.
- Expanded integration and security testing.

## Author

**Mahesh Bagali**

- GitHub: [mahesh-bagali](https://github.com/mahesh-bagali)
- Project: [PDF RAG Assistant](https://github.com/mahesh-bagali/pdf-rag-assistant)
