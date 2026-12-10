# PDF RAG Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about PDF documents and receive context-aware answers using Large Language Models (LLMs).

The application retrieves relevant text chunks from a PDF document using semantic similarity search and passes the retrieved context to an LLM to generate accurate, context-grounded responses.

## Features

- **PDF Loading:** Extracts text from PDF documents.
- **Text Chunking:** Splits extracted text into smaller chunks using Recursive Character Text Splitter.
- **Text Embeddings:** Converts text chunks into vector representations using Hugging Face Embeddings.
- **Vector Search:** Retrieves the most relevant chunks based on semantic similarity.
- **LLM Integration:** Uses Groq API with Llama/GPT-OSS models to generate responses.
- **Context-Grounded Answers:** Instructs the LLM to answer using the retrieved context only.
- **REST API:** Exposes the RAG functionality through FastAPI.
- **Docker Support:** Containerizes the application for easier deployment and execution.

## Architecture

The application follows a simple RAG pipeline:

```text
                 PDF Document
                       |
                       v
                  PDF Loader
                       |
                       v
                 Text Chunking
                       |
                       v
              Hugging Face Embeddings
                       |
                       v
                  Vector Store
                       |
                       |
User Question ---------+
       |
       v
 Semantic Similarity Search
       |
       v
  Retrieved Context
       |
       v
   Groq LLM
       |
       v
  Generated Answer
```

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend | FastAPI |
| LLM Framework | LangChain |
| LLM Provider | Groq |
| Embeddings | Hugging Face |
| Text Splitting | RecursiveCharacterTextSplitter |
| Containerization | Docker |
| API Documentation | Swagger UI |

## Project Structure

```text
pdf-rag-assistant/
│
├── app/
│   ├── api/
│   │   └── main.py
│   ├── core/
│   │   │   └── config.py
│   └── rag/
│       ├── engine.py
│       ├── loader.py
│       ├── chunker.py
│       ├── embeddings.py
│       └── vectorstore.py
│
├── Docker/
│   └── Dockerfile
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-assistant.git

cd pdf-rag-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

Make sure to keep your `.env` file private and never commit it to GitHub.

### 5. Configure the PDF

Update the PDF path and RAG settings in the configuration file:

- `PDF_PATH`
- `CHUNK_SIZE`
- `CHUNK_OVERLAP`
- `EMBEDDING_MODEL_NAME`
- `TOP_K`

### 6. Run the Application

```bash
uvicorn app.api.main:app --host 0.0.0.0 --port 8000
```

Open Swagger UI:

```text
http://localhost:8000/docs
```

## Running with Docker

### 1. Build the Docker Image

```bash
docker build -t pdf-rag-assistant:latest -f Docker/Dockerfile .
```

### 2. Run the Container

```bash
docker run -d \
  --name pdf-rag-container \
  -p 8000:8000 \
  --env-file .env \
  pdf-rag-assistant:latest
```

### 3. Access the API

```text
http://localhost:8000/docs
```

### Useful Docker Commands

```bash
# View running containers
docker ps

# View application logs
docker logs pdf-rag-container

# Stop the container
docker stop pdf-rag-container

# Start the container
docker start pdf-rag-container
```

## How It Works

1. The PDF loader extracts text from the configured document.
2. The text chunker divides the extracted content into manageable chunks with overlapping sections.
3. Hugging Face Embeddings converts the chunks into numerical vectors.
4. The vector store indexes the embeddings for similarity search.
5. When a user submits a question, the system retrieves the most relevant chunks.
6. The retrieved context and user question are passed to the LLM.
7. The LLM generates an answer based on the provided context.

## Future Improvements

- Support uploading multiple PDF documents.
- Add conversational memory for follow-up questions.
- Improve retrieval using hybrid search.
- Add document metadata filtering.
- Implement RAG evaluation to measure retrieval and answer quality.

## License

This project is intended for educational and portfolio purposes.
