# 🤖 AI Document Chatbot – RAG Application

An AI-powered document chatbot that allows users to upload PDF documents and ask questions based on their content.

Built using **Python, FastAPI, React, OpenAI Embeddings, and ChromaDB**, this application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document information and generate contextual answers.

## 🚀 Project Overview

Reading and searching through large PDF documents can be time-consuming.

This project solves that problem by allowing users to upload PDF files and interact with their content using natural language questions.

The application extracts text, divides it into smaller chunks, generates vector embeddings, stores them in ChromaDB, and retrieves relevant information to generate AI-powered answers.

## ✨ Key Features

- 📄 Upload PDF documents
- 📝 Extract text from PDF files
- ✂️ Split document text into smaller chunks
- 🧠 Generate embeddings using OpenAI
- 🗄️ Store and retrieve embeddings using ChromaDB
- 🔍 Perform semantic search
- 💬 Ask natural language questions
- 🤖 Generate contextual answers using an LLM
- ⚡ React-based user interface
- 🔗 FastAPI backend integration

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| UI Framework | Material UI |
| Backend | Python, FastAPI |
| AI / LLM | OpenAI |
| Embedding Model | text-embedding-3-small |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| API Communication | Axios |
| Development Tools | VS Code, Swagger UI |

## 🏗️ RAG Architecture

The application follows a Retrieval-Augmented Generation workflow.

### Document Upload Workflow

1. User uploads a PDF document.
2. FastAPI receives the document.
3. PyPDF extracts text from the PDF.
4. Extracted text is divided into smaller chunks.
5. OpenAI generates vector embeddings.
6. ChromaDB stores the document chunks and embeddings.

### Question Answering Workflow

1. User enters a question in the React interface.
2. React sends the question to FastAPI.
3. OpenAI generates an embedding for the question.
4. ChromaDB retrieves relevant document chunks through semantic search.
5. Relevant context is passed to the language model.
6. The language model generates an answer based on the retrieved context.
7. The answer is displayed in the React application.

## 📁 Project Structure

```text
AI-Document-Chatbot/
│
├── backend/
│   ├── main.py
│   └── services/
│       ├── embedding_service.py
│       ├── vector_store.py
│       └── chat_service.py
│
├── frontend/
│   ├── src/
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── index.html
│
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git
- OpenAI API key

### 1. Clone the Repository

```bash
git clone https://github.com/Divya779106/AI-Document-Chatbot.git

cd AI-Document-Chatbot
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

Install the backend dependencies:

```bash
pip install fastapi "uvicorn[standard]" pypdf python-multipart openai python-dotenv chromadb
```

Configure your OpenAI API key in a local `.env` file using the environment variable expected by the backend code.

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open Swagger documentation:

http://127.0.0.1:8000/docs

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React application:

```bash
npm run dev
```

Open the application:

http://localhost:5173/

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/upload-pdf` | Upload and process PDF |
| POST | `/search` | Search relevant document chunks |
| POST | `/chat` | Ask questions about documents |

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding Retrieval-Augmented Generation (RAG).
- Working with LLMs and vector embeddings.
- Implementing semantic search.
- Integrating ChromaDB with Python.
- Building REST APIs using FastAPI.
- Connecting React applications with AI-powered backend services.
- Processing PDF documents for AI applications.

## 🔮 Future Enhancements

- Support for multiple document formats.
- Document-specific search and retrieval.
- Chat history and conversation management.
- Improved document management.
- Authentication and user management.
- Deployment to a cloud platform.

## 👩‍💻 Author

**Divya**

GitHub: https://github.com/Divya779106

---

⭐ If you find this project interesting, consider giving the repository a star!

