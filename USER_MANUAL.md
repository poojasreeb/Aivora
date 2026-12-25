# Aivora – AI-Powered Document Intelligence

**Aivora** is a locally running AI-powered document question-answering system that enables users to interact with their documents using natural language.

It combines Optical Character Recognition (OCR), semantic search, vector embeddings, and Large Language Models (LLMs) to extract information and generate context-based answers from uploaded documents.

## Overview

Finding specific information in lengthy documents can be difficult and time-consuming. Aivora simplifies this process by allowing users to upload documents and ask questions directly instead of manually searching through every page.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate answers using a locally running language model.

## Problem Statement

Traditional document searching primarily relies on keyword matching. This can make it difficult to identify relevant information when users phrase their questions differently from the original document.

Aivora addresses this limitation through semantic retrieval and AI-based answer generation.

## Objectives

- Simplify information retrieval from documents.
- Support multiple document formats.
- Extract text from scanned documents using OCR.
- Retrieve contextually relevant information using semantic search.
- Generate natural-language answers using an LLM.
- Enable local AI processing without depending on paid cloud APIs.

## Key Features

- **Multi-format Support:** PDF, DOCX, PNG, JPG and JPEG.
- **Text Extraction:** Extracts text from digital documents.
- **OCR Integration:** Recognizes text in scanned documents and images.
- **Semantic Search:** Understands the meaning of questions rather than relying only on exact keywords.
- **Vector Search:** Uses FAISS for similarity-based retrieval.
- **AI Question Answering:** Generates responses using a local language model.
- **RAG Architecture:** Combines document retrieval with answer generation.
- **Local Execution:** Designed to run on the user's computer.

## System Architecture

Aivora follows a Retrieval-Augmented Generation architecture.

```text
              DOCUMENT UPLOAD
                     |
                     v
             DOCUMENT PROCESSING
                     |
          +----------+----------+
          |                     |
      Digital Files        Scanned Files
          |                     |
      Text Extraction       OCR Processing
          |                     |
          +----------+----------+
                     |
                     v
               TEXT CHUNKING
                     |
                     v
            EMBEDDING GENERATION
                     |
                     v
               FAISS VECTOR STORE
                     |
                     |
USER QUESTION -------+
       |
       v
QUESTION EMBEDDING
       |
       v
SEMANTIC SIMILARITY SEARCH
       |
       v
RELEVANT DOCUMENT CHUNKS
       |
       v
RETRIEVED CONTEXT + QUESTION
       |
       v
       LOCAL LLM
       |
       v
   ANSWER GENERATION
       |
       v
    STREAMLIT UI
```

## RAG Workflow

### 1. Document Ingestion
Users upload supported documents through the application interface.

### 2. Text Extraction
The system extracts document content using:
- PyMuPDF for PDF files.
- python-docx for Word documents.
- Tesseract OCR for scanned PDFs and images.

### 3. Text Chunking
The extracted content is divided into smaller text sections to make retrieval more effective.

### 4. Embedding Generation
Each text section is converted into a numerical vector using a Sentence Transformers embedding model.

### 5. Vector Storage
FAISS stores the embeddings and enables efficient similarity-based retrieval.

### 6. Query Processing
The user's question is converted into an embedding and compared with the stored document embeddings.

### 7. Context Retrieval
The most relevant document sections are selected and provided as context.

### 8. Response Generation
The local Ollama language model receives the retrieved context and user's question to generate a natural-language response.

### 9. Result Presentation
The generated answer is displayed in the Streamlit application.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| PDF Processing | PyMuPDF |
| Word Processing | python-docx |
| OCR | Tesseract OCR |
| Image Processing | Pillow |
| Embedding Framework | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| LLM Runtime | Ollama |
| Language Model | Qwen 2.5 (configured local variant) |

## Project Structure

```text
Aivora/
│
├── backend/
│   ├── document_processor.py
│   ├── embedding_engine.py
│   ├── vector_store.py
│   └── rag_engine.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── README.md
├── USER_MANUAL.md
└── .gitignore
```

## Installation

### Prerequisites

- Python 3.10 or compatible version.
- Tesseract OCR.
- Ollama.
- Git.

### Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Aivora
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure the Local Language Model

Download the model configured in the application. For example:

```bash
ollama pull qwen2.5:0.5b
```

The downloaded model name must match the model configured in the application.

### Run Aivora

```bash
python -m streamlit run frontend/app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Performance Evaluation

Aivora's performance should be evaluated using a prepared set of documents, questions, and manually verified expected answers.

The following metrics can be used:

| Metric | Purpose |
|---|---|
| Text Extraction Quality | Evaluates extracted text accuracy |
| Retrieval Precision@K | Measures relevance of retrieved passages |
| Retrieval Recall@K | Measures how many relevant passages are retrieved |
| Answer Correctness | Evaluates generated answer accuracy |
| Faithfulness | Checks whether answers are supported by retrieved context |
| Response Time | Measures query processing and generation time |

**Accuracy status:** No verified benchmark percentage is currently claimed. Actual results should be reported after systematic testing.

## Limitations

- OCR performance depends on document quality and image resolution.
- Smaller language models may generate incomplete answers.
- Retrieval performance depends on chunking and embedding quality.
- Local model execution requires sufficient system memory.
- Language support depends on the selected embedding and generation models.
- Data persistence and multi-user capabilities depend on the implemented storage system.

## Future Enhancements

- Persistent document storage.
- Improved document chunking and retrieval.
- Multilingual document processing.
- Conversation history.
- Document summarization.
- Advanced RAG evaluation.
- Support for additional document formats.
- Improved document management and user experience.

## Documentation

For detailed instructions on installation, configuration, document uploads, question answering, and troubleshooting, refer to **[USER_MANUAL.md](USER_MANUAL.md)**.

## License

Developed as an educational and research project. A suitable open-source license can be added before public distribution.