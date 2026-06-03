# 📄 PDF Question Answering API with FastAPI, ChromaDB & Groq

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their contents. The application extracts text from PDFs, generates embeddings, stores them in ChromaDB, retrieves relevant document chunks, and uses Groq's Llama model to generate contextual answers.

---

## 🚀 Features

- Upload PDF documents via API
- Extract text from PDFs using PyPDF
- Split documents into manageable chunks
- Generate embeddings using Sentence Transformers
- Store vectors in ChromaDB
- Retrieve relevant content through semantic search
- Generate answers using Groq LLM
- FastAPI-powered REST API

---

## 🏗️ System Architecture

```text
PDF Upload
    │
    ▼
Text Extraction (PyPDF)
    │
    ▼
Text Chunking (LangChain)
    │
    ▼
Embeddings Generation
(Sentence Transformers)
    │
    ▼
Vector Storage
(ChromaDB)
    │
    ▼
User Question
    │
    ▼
Similarity Search
(ChromaDB)
    │
    ▼
Relevant Context
    │
    ▼
Groq LLM
    │
    ▼
Generated Answer
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| FastAPI | API Framework |
| PyPDF | PDF Text Extraction |
| LangChain | Text Splitting |
| Sentence Transformers | Embedding Generation |
| ChromaDB | Vector Database |
| Groq | Large Language Model |
| Python Dotenv | Environment Variables |

---

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/pdf-rag-api.git

cd pdf-rag-api
```

### Create a Virtual Environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
API_KEY=your_groq_api_key
```

---

## ▶️ Running the Application

```bash
uvicorn pdf_qa:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 📤 Upload PDF

### Endpoint

```http
POST /uploadfile
```

### Example Request

```bash
curl -X POST \
'http://127.0.0.1:8000/uploadfile' \
-F 'file=@sample.pdf'
```

### Response

```json
{
  "message": "PDF uploaded and processed successfully"
}
```

---

## ❓ Ask Questions

### Endpoint

```http
POST /ask
```

### Request Body

```json
{
  "question": "What is the main topic of the document?"
}
```

### Example Request

```bash
curl -X POST \
'http://127.0.0.1:8000/ask' \
-H 'Content-Type: application/json' \
-d '{
      "question":"What is the main topic of the document?"
    }'
```

### Response

```json
"Generated answer based on retrieved document context."
```

---

## 📂 Project Structure

```text
project/
│
├── pdf_qa.py
├── .env
├── requirements.txt
├── README.md
│
└── uploads/
```

---

## 🔍 How It Works

### 1. Upload PDF

The PDF is uploaded through the `/uploadfile` endpoint.

```python
contents = await file.read()
reader = PdfReader(io.BytesIO(contents))
```

### 2. Extract Text

Text is extracted page-by-page from the PDF.

```python
for page in reader.pages:
    text += page.extract_text()
```

### 3. Split Text into Chunks

```python
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
```

### 4. Generate Embeddings

```python
embeddings = model.encode(chunks)
```

Model used:

```text
sentence-transformers/all-MiniLM-L6-v2
```

### 5. Store Embeddings

```python
collection.add(
    ids=[f"id{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings
)
```

### 6. Retrieve Relevant Chunks

```python
results = collection.query(
    query_texts=[question],
    n_results=2
)
```

### 7. Generate Answer

Retrieved chunks are sent to Groq's Llama model.

```python
client.chat.completions.create(...)
```

---

## ⚠️ Limitations

- Data is stored in-memory
- No persistent storage
- No authentication
- Single ChromaDB collection
- No document-level separation
- No chat history

---

## 🚀 Future Improvements

- Persistent ChromaDB storage
- Multi-user support
- Authentication and authorization
- Document metadata filtering
- Streaming responses
- Chat memory
- Docker deployment
- Cloud deployment (AWS/GCP/Azure)

---

## 📋 Requirements

```txt
fastapi
uvicorn
pypdf
langchain-text-splitters
sentence-transformers
chromadb
groq
python-dotenv
pydantic
```

Generate automatically:

```bash
pip freeze > requirements.txt
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---


