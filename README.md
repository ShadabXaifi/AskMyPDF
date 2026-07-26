<div align="center">

# 📚 AskMyPDF

### 🚀 AI-Powered PDF Chatbot using **LangChain**, **Google Gemini**, **ChromaDB** & **Streamlit**

Chat naturally with your PDF documents using Retrieval-Augmented Generation (RAG).

Upload a PDF, automatically build a vector database, and ask questions with AI-powered semantic search.

---

<p align="center">

<img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/LangChain-Framework-00A67E?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google"/>
<img src="https://img.shields.io/badge/ChromaDB-Vector%20Database-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/RAG-Retrieval%20Augmented%20Generation-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge"/>

</p>

---

### ⭐ If you like this project, don't forget to Star this repository!

</div>


---

# ✨ Features

## 📄 PDF Management

- Upload PDF documents
- Support for multiple PDFs
- Automatic PDF library
- Delete PDFs
- Persistent storage
- Smart document selection

---

## 🧠 AI Features

- Retrieval-Augmented Generation (RAG)
- Google Gemini LLM
- Gemini Embeddings
- Semantic Search
- Context-aware Responses
- Hallucination Reduction

---

## ⚡ Performance

- Chroma Vector Database
- Persistent Vector Storage
- Lazy Loading
- Fast Retrieval
- Efficient Chunking
- Optimized Search

---

## 🎨 User Experience

- Beautiful Streamlit UI
- ChatGPT-style Chat Interface
- Chat History
- Professional Sidebar
- Status Indicators
- Error Handling

---

# 🏗 Project Architecture

```text
                        ┌──────────────────┐
                        │     PDF File     │
                        └────────┬─────────┘
                                 │
                                 ▼
                     ┌──────────────────────┐
                     │    PyPDFLoader       │
                     └────────┬─────────────┘
                              │
                              ▼
                ┌─────────────────────────────┐
                │ RecursiveCharacterSplitter  │
                └────────────┬────────────────┘
                             │
                             ▼
              ┌────────────────────────────────┐
              │ Google Gemini Embeddings       │
              └─────────────┬──────────────────┘
                            │
                            ▼
                 ┌────────────────────────┐
                 │      ChromaDB          │
                 │   Vector Database      │
                 └──────────┬─────────────┘
                            │
                            ▼
                  ┌────────────────────┐
                  │     Retriever      │
                  └─────────┬──────────┘
                            │
                            ▼
                 ┌────────────────────────┐
                 │  Prompt Template       │
                 └──────────┬─────────────┘
                            │
                            ▼
                 ┌────────────────────────┐
                 │   Google Gemini LLM    │
                 └──────────┬─────────────┘
                            │
                            ▼
                 ┌────────────────────────┐
                 │   Final AI Response    │
                 └────────────────────────┘
```

---

# 🎯 What is AskMyPDF?

**AskMyPDF** is a professional Retrieval-Augmented Generation (RAG) application that allows users to interact with PDF documents using natural language.

Instead of manually searching through lengthy documents, users can simply ask questions in plain English. The application retrieves the most relevant document chunks using semantic search, sends them to Google's Gemini model, and generates accurate answers based only on the uploaded document.

Unlike a traditional chatbot, AskMyPDF does **not** rely on general knowledge. Every response is grounded in the selected PDF, making the system significantly more reliable and reducing hallucinations.

---

# 🔥 Key Highlights

- ✅ Retrieval-Augmented Generation (RAG)
- ✅ Google Gemini Integration
- ✅ Chroma Persistent Vector Database
- ✅ Semantic Search
- ✅ Multi-PDF Support
- ✅ Professional Project Structure
- ✅ Modular Architecture
- ✅ Lazy Loading
- ✅ Persistent Storage
- ✅ Clean Codebase
- ✅ Production-ready Folder Structure
- ✅ Beginner Friendly
- ✅ Easily Extendable

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| Framework | LangChain |
| LLM | Google Gemini |
| Embeddings | Gemini Embedding Model |
| Vector Database | ChromaDB |
| UI | Streamlit |
| Document Loader | PyPDFLoader |
| Text Splitting | RecursiveCharacterTextSplitter |

---

---

# 📂 Project Structure

The project follows a clean and modular architecture where every component has a specific responsibility.

```text
AskMyPDF/
│
├── app.py                         # Streamlit application UI
│
├── uploads/                       # Uploaded PDF files
│
├── vector_db/                     # Persistent Chroma vector databases
│
├── src/
│   │
│   ├── config.py                  # Application configuration
│   │
│   ├── loader.py                  # PDF document loading
│   │
│   ├── splitter.py                # Text chunking logic
│   │
│   ├── embeddings.py              # Gemini embedding model
│   │
│   ├── vectorstore.py             # ChromaDB operations
│   │
│   ├── retriever.py               # Similarity search configuration
│   │
│   ├── prompt.py                  # RAG prompt template
│   │
│   ├── rag_chain.py               # LLM + Retriever pipeline
│   │
│   ├── ingest.py                  # PDF indexing pipeline
│   │
│   ├── query.py                   # Question answering engine
│   │
│   └── utils.py                   # Helper utilities
│
├── .env                           # API keys
├── requirements.txt               # Dependencies
├── README.md                      # Documentation
└── .gitignore
```

---

# 🧠 How AskMyPDF Works?

The complete workflow follows a professional RAG pipeline.

## 1. Document Upload

User uploads a PDF document through the Streamlit interface.

```
User
 |
 |
 ▼
PDF Document
```

---

## 2. Document Loading

The PDF is processed using LangChain's document loader.

```python
PyPDFLoader()
```

The loader extracts text from every page and converts it into LangChain documents.

Example:

```
PDF Page 1
     |
     ▼
Document Object

PDF Page 2
     |
     ▼
Document Object
```

---

## 3. Text Splitting

Large documents cannot directly be sent to an LLM.

Therefore, the document is divided into smaller meaningful chunks.

Using:

```
RecursiveCharacterTextSplitter
```

Example:

```
Original Document

------------------------------------------------

A very large PDF containing 100 pages


After Splitting

Chunk 1
Chunk 2
Chunk 3
Chunk 4

------------------------------------------------
```

Each chunk keeps context using overlap.

Example:

```
Chunk 1

"The RAG architecture combines..."

        |
        | overlap
        ▼

Chunk 2

"...combines retrieval with generation..."
```

---

## 4. Creating Embeddings

Each text chunk is converted into a numerical representation called an embedding.

Using:

```
Google Gemini Embedding Model
```

Example:

```
Text:

"Python is a programming language"


        ↓


Embedding Vector:

[0.023, 0.421, -0.112, ...]
```

The vector represents the meaning of the text.

---

## 5. Storing in ChromaDB

The generated vectors are stored inside ChromaDB.

```
                ChromaDB

┌──────────────────────────────┐
│                              │
│  Vector  → Document Chunk    │
│                              │
│  Vector  → Document Chunk    │
│                              │
│  Vector  → Document Chunk    │
│                              │
└──────────────────────────────┘
```

The database is persisted locally, so users don't need to recreate embeddings every time.

---

# 🔎 Question Answering Flow

When a user asks a question:

Example:

```
"What is the main topic of this PDF?"
```

The system performs:

```
User Question

       |
       ▼

Convert Question into Embedding

       |
       ▼

Search Similar Vectors

       |
       ▼

Retrieve Relevant Chunks

       |
       ▼

Send Context + Question to Gemini

       |
       ▼

Generate Final Answer
```

---

# 🏗 RAG Pipeline Explanation

## Traditional LLM

```
User Question

      ↓

LLM

      ↓

Answer
```

Problem:

- May hallucinate
- Does not know private documents
- Cannot access uploaded PDFs


---

## Retrieval Augmented Generation

```
User Question

      ↓

Retriever

      ↓

Relevant Document Context

      ↓

Prompt + Context

      ↓

LLM

      ↓

Accurate Answer
```

Advantages:

✅ Uses private data  
✅ Reduces hallucination  
✅ Provides document-grounded answers  
✅ More reliable responses  

---

# 🔐 Environment Setup

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/AskMyPDF.git

cd AskMyPDF
```

---

## 2. Create Virtual Environment

Using Python:

```bash
python -m venv .venv
```

Activate:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

uv sync
```

---

# 🔑 API Configuration

Create a file:

```
.env
```

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

The application automatically loads environment variables using:

```python
load_dotenv()
```

---

# ▶️ Run Application

Start Streamlit:

```bash
streamlit run app.py
```

The application will open in your browser:

```
http://localhost:8501
```

---

# 💬 Example Questions

After uploading a PDF, you can ask:

```
Summarize this document.

What are the main points?

Explain chapter 3.

Find important conclusions.

What is mentioned about X topic?

Create a short summary.
```

---

---

# 🎨 User Interface Preview

AskMyPDF provides a clean and interactive interface built with Streamlit.

## 🏠 Home Interface

The application provides:

- PDF upload section
- Available document library
- Current document status
- Chat interface

```
User
 |
 ▼
Upload PDF
 |
 ▼
Create Vector Database
 |
 ▼
Start Conversation
```


---

# 📤 Document Processing

When a PDF is uploaded, AskMyPDF automatically performs:

```
PDF Upload

     |
     ▼

Document Loading

     |
     ▼

Text Extraction

     |
     ▼

Text Chunking

     |
     ▼

Embedding Generation

     |
     ▼

ChromaDB Storage

     |
     ▼

Ready For Questions
```

---

# 💬 AI Chat Interface

Users can interact with documents naturally.

Example:

```
User:

"What is the main objective of this research paper?"



AskMyPDF:

"The main objective of the research paper is..."
```

The answer is generated only from the uploaded document context.


---

# ⭐ Core Features Explained

## 1. Retrieval-Augmented Generation (RAG)

AskMyPDF uses a complete RAG architecture.

Instead of directly asking an LLM:

```
Question → LLM → Answer
```

The application follows:

```
Question

    ↓

Semantic Search

    ↓

Relevant PDF Information

    ↓

Gemini LLM

    ↓

Final Answer
```

This makes responses:

- More accurate
- More relevant
- Document-specific


---

# 2. Persistent Vector Database

AskMyPDF uses ChromaDB as the vector database.

Benefits:

✅ No repeated embedding generation

✅ Faster startup

✅ Persistent document memory

✅ Multiple PDF storage


Example:

```
uploads/

 ├── python.pdf
 ├── machine-learning.pdf


vector_db/

 ├── python
 ├── machine-learning
```

Each document has its own independent vector database.

---

# 3. Semantic Search

Traditional search:

```
Search exact words
```

Example:

```
"car"
```

will not always find:

```
"automobile"
```

---

Semantic search understands meaning.

Example:

Question:

```
"Who created Python?"
```

The system can retrieve:

```
"Python was developed by Guido van Rossum..."
```

even if exact words are different.


---

# 4. Intelligent Document Management

AskMyPDF supports:

## Upload Documents

```
Upload PDF
     |
     ▼
Save Document
     |
     ▼
Index Document
```

---

## Existing Documents

Previously uploaded PDFs remain available.

Example:

```
Available Documents:

📄 Python Basics.pdf

📄 AI Fundamentals.pdf

📄 RAG Guide.pdf
```

---

## Delete Documents

Deleting a PDF removes:

```
PDF File

+

Associated Chroma Vector Database
```

Keeping the system clean.

---

# 5. Lazy Loading

AskMyPDF does not initialize everything immediately.

Instead:

```
Application Start

        ↓

User asks question

        ↓

Load Required Components

        ↓

Generate Answer
```

Benefits:

- Faster application startup
- Less memory usage
- Better performance


---

# ⚙️ Configuration

All important settings are centralized inside:

```
src/config.py
```

Example:

```python
CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

TOP_K_RESULTS = 4

TEMPERATURE = 0
```

---

# 📝 Chunk Configuration

## Chunk Size

Controls how much text is stored in each vector.

Example:

```
Large PDF

        ↓

Chunk 1 (1000 characters)

Chunk 2 (1000 characters)

Chunk 3 (1000 characters)
```

---

## Chunk Overlap

Maintains context between chunks.

Example:

```
Chunk 1:

"The RAG system uses retrieval..."


Overlap:


Chunk 2:

"...uses retrieval with generation..."
```

This prevents losing important information.

---

# 🔍 Retrieval Configuration

AskMyPDF uses:

```python
search_type = "mmr"
```

Maximum Marginal Relevance (MMR) provides:

- Relevant results
- Diverse results
- Reduced duplicate chunks


Example:

Instead of:

```
Chunk 1
Chunk 1 duplicate
Chunk 1 duplicate
```

MMR retrieves:

```
Chunk 1
Chunk 5
Chunk 12
Chunk 18
```

---

# 🧪 Testing Checklist

Before deployment, test:

## PDF Upload

```
✔ Upload PDF
✔ Save PDF
✔ Display PDF
```

---

## Indexing

```
✔ Create embeddings
✔ Store vectors
✔ Create Chroma database
```

---

## Question Answering

```
✔ Ask questions

✔ Retrieve correct context

✔ Generate answer
```

---

## Persistence

```
✔ Restart application

✔ Existing PDF available

✔ No re-indexing required
```

---

# 🐛 Error Handling

AskMyPDF handles common issues:

| Error | Solution |
|---|---|
| Empty question | Shows warning |
| Missing PDF | Requests upload |
| Missing database | Requests indexing |
| Invalid request | Shows error message |
| API failure | Displays error |

---

# 📊 Performance Considerations

The application is optimized using:

| Optimization | Benefit |
|-|-|
| Persistent ChromaDB | Avoid repeated embeddings |
| Lazy Loading | Faster startup |
| Modular Architecture | Easier maintenance |
| MMR Retrieval | Better results |
| Chunk Optimization | Better context |

---


## 📚 Document Features

- [ ] Multiple PDF chat at the same time
- [ ] PDF preview inside application
- [ ] Page number citations
- [ ] Source document references
- [ ] Document search
- [ ] Document metadata extraction


---


# 🏆 Technical Highlights

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Vector Databases
- Embedding Models
- Semantic Search
- Prompt Engineering
- LangChain Architecture
- Streamlit Application Development


---

# 🧑‍💻 Learning Outcomes

Building AskMyPDF helped in understanding:

## Generative AI

- How LLM applications work
- Prompt engineering
- Context management
- Hallucination control


## RAG Systems

- Document ingestion
- Text splitting strategies
- Embedding generation
- Vector similarity search
- Retrieval pipelines


## Software Engineering

- Clean project structure
- Separation of responsibilities
- Configuration management
- Error handling
- Scalable architecture

```

</div>


---

# ⭐ Support

If this project helped you learn something new or you found it useful:

⭐ Star this repository

🍴 Fork it

📢 Share it


Your support motivates further development.


---

# 📌 Final Project Summary

**AskMyPDF** is a complete Retrieval-Augmented Generation application that transforms static PDF documents into interactive AI-powered knowledge assistants.

The project combines:

```
PDF Processing

      +

Semantic Search

      +

Vector Database

      +

Large Language Model

      +

Modern UI
```

to create a reliable document question-answering system.

---

<div align="center">

## 🚀 Built with ❤️ using Generative AI

### AskMyPDF

**Chat. Search. Understand.**

</div>
