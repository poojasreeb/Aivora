Intelligent Document AI
A locally running document question-answering application that lets
users upload documents, extract their text, search for relevant
information, and ask questions through a chat interface.
Project status: This README describes the prototype architecture
and workflow established during development: Streamlit, Python
document processing, Tesseract OCR, Sentence Transformers
(all-MiniLM-L6-v2), FAISS, and Ollama (qwen2.5:0.5b). Confirm the
model names and commands against your current code before publishing.
Features not yet implemented are identified as planned or limitations.

1. Overview
Intelligent Document AI combines document extraction, semantic search,
and a local language model in a Retrieval-Augmented Generation (RAG)
workflow.

Instead of asking the language model to answer from its general training
alone, the application first searches the uploaded document content for
relevant passages. Those passages are then supplied to the language
model as context for its answer.
Main capabilities
- Upload supported documents through a Streamlit interface.
- Extract selectable text from PDFs.
- Use OCR for scanned or image-based PDF pages and image files.
- Extract paragraph text from DOCX files.
- Convert extracted text into vector embeddings.
- Search for relevant text using FAISS.
- Generate answers using a locally running Ollama model.
- Ask questions through a chat-style interface.
Current technology stack
  Layer                   Technology              Purpose
  User interface          Streamlit               Upload documents and
chat

  PDF extraction          PyMuPDF                 Extract text from PDFs

  DOCX extraction         python-docx             Extract paragraphs from
Word files

  OCR                     Tesseract + pytesseract Read text from scanned
pages and images

  Image handling          Pillow                  Open and prepare image
files

  Embeddings              Sentence Transformers,  Convert text and
all-MiniLM-L6-v2      questions into vectors

  Vector search           FAISS (faiss-cpu)     Retrieve semantically
similar passages

  Language model          Ollama, qwen2.5:0.5b  Generate an answer from
retrieved context
Programming language    Python                  Application logic
The application is designed to run locally. The embedding model must be
downloaded the first time it is used, and Ollama must have the selected
language model downloaded. After setup, normal inference can run without
sending document content to a cloud AI API.
2. How the system works
The application follows a Retrieval-Augmented Generation (RAG) pipeline.
                 USER
                   |
                   v
          Streamlit interface
                   |
          Upload a document
                   |
                   v
          Document processor
            /           \
           /             \
   PDF / DOCX / Image   Scanned PDF page
           |             |
    Text extraction      OCR
           \             /
            \           /
             v         v
             Extracted text
                   |
             Split into chunks
                   |
                   v
          Sentence Transformer
             creates vectors
                   |
                   v
             FAISS index
                   |
          User asks a question
                   |
                   v
        Embed the question
                   |
                   v
        FAISS similarity search
                   |
          Retrieve top passages
                   |
                   v
       Build context + user question
                   |
                   v
           Ollama local LLM
                   |
                   v
           Answer in Streamlit
Stage 1: Document upload
The user selects one or more supported files in the Streamlit interface.
The application identifies the file type and sends it to the appropriate
extraction function.

Supported formats in the current prototype:
- PDF (.pdf)
- Word document (.docx)
- Image (.png, .jpg, .jpeg)
Stage 2: Text extraction and OCR
PDF: PyMuPDF attempts to extract selectable text from each page. If
a page contains very little extractable text, the application renders
the page as an image and sends it to Tesseract OCR.

DOCX: python-docx extracts paragraph text from the Word document.

Images: Pillow opens the image and pytesseract sends it to Tesseract
for OCR.

OCR quality depends on image resolution, focus, contrast, page
alignment, language data, and document layout. Tables, handwriting,
multi-column pages, and unusual fonts may be extracted incorrectly.
Stage 3: Chunking
The extracted content is divided into smaller text units (chunks) so
that the application can search for relevant sections instead of passing
an entire document to the language model.

In the initial prototype, text was grouped at page level for PDFs, while
DOCX and image extraction may produce a single text unit. This is simple
but is not a full token-aware chunking strategy. If the current code
still uses page-level chunks, very long pages may exceed practical
context limits and short relevant passages may be harder to isolate.
Stage 4: Embedding generation
The embedding model sentence-transformers/all-MiniLM-L6-v2 converts
each text chunk into a 384-dimensional numerical vector. The same model
converts the user's question into a vector.

The model is an English-focused general-purpose sentence embedding
model. It is most suitable when documents and questions are primarily in
English. Other languages, mixed-language content, domain-specific
terminology, and OCR errors can reduce retrieval quality.
Stage 5: FAISS indexing and retrieval
FAISS stores the chunk vectors and searches for vectors similar to the
question vector. With normalized embeddings and an inner-product index,
the score corresponds to cosine similarity.

The prototype retrieves a small number of top-matching chunks (the
original configuration used top_k=5). Retrieval quality depends on
chunk size, text quality, embedding suitability, and the selected top-k
value.

A similarity score is a ranking signal, not a probability that a passage
is correct.
Stage 6: Answer generation
The RAG engine combines the user's question with the retrieved passages
and sends that prompt to Ollama. The local Qwen model generates a
response based on the supplied context.

The prompt is intended to keep the answer grounded in the retrieved
document content and to mention page information when available. A small
language model can still misunderstand context, omit details, or produce
unsupported statements. Always verify important answers against the
source document.
Stage 7: Display
Streamlit displays the response in the chat interface. The user can ask
follow-up questions and continue exploring the uploaded content while
the application session and its in-memory index remain active.
3. Project structure
The prototype uses the following structure:
Intelligent_Document_AI/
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
├── .gitignore
└── README.md
Responsibilities of the main files
  File                                Responsibility
  frontend/app.py                   Streamlit UI, file upload,
processing workflow, chat
interaction

  backend/document_processor.py     PDF, DOCX, and image text
extraction; OCR fallback

  backend/embedding_engine.py       Load the embedding model and encode
text

  backend/vector_store.py           Add vectors and text records to
FAISS; similarity search

  backend/rag_engine.py             Retrieve context, construct prompt,
call Ollama, return answer

  requirements.txt                  Python package dependencies
.gitignore                        Excludes virtual environments,
caches, local storage, and
generated files from Git
If your actual repository has additional files or a different structure,
update this section to match it.
4. Requirements
- Windows 10/11 (the commands below use PowerShell).
- Python 3.10 or a compatible version supported by your installed
  dependencies.
- Git (optional, for cloning and version control).
- Tesseract OCR installed on Windows.
- Ollama installed on Windows.
- Sufficient RAM for the embedding model and local language model. An
  8 GB laptop may run into memory pressure, especially when other
  applications are open. A small model is not guaranteed to run on
  every 8 GB system.
No dedicated NVIDIA GPU is required for the CPU configuration. CPU
inference may be slower.
5. Installation and setup
Step 1: Clone the repository
git clone https://github.com/<your-username>/Intelligent_Document_AI.git
cd Intelligent_Document_AI
Replace the example URL with your repository URL. If the project is
already on your computer, open PowerShell in the project root instead.
Step 2: Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
If PowerShell blocks activation, use the Python executable in the
virtual environment directly or follow your organization's PowerShell
execution policy guidance. Do not change system-wide security settings
unnecessarily.
Step 3: Install Python dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
For a CPU-only PyTorch setup, install a compatible CPU build of PyTorch
according to the official PyTorch installation selector before
installing packages that depend on it. Package versions should be kept
compatible with one another.
Step 4: Install and verify Tesseract OCR
Install the Windows build of Tesseract OCR and include the English
language data.

If it is installed in the default location, the Python configuration in
document_processor.py should point to:
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
Verify it in PowerShell:
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --version
If Tesseract is installed elsewhere, update the path to the actual
executable location.
Step 5: Install and verify Ollama
Install Ollama for Windows, open a new terminal, and check:
ollama --version
Download the model configured in backend/rag_engine.py. If the code
uses Qwen 2.5 0.5B:
ollama pull qwen2.5:0.5b
Test the model:
ollama run qwen2.5:0.5b
Enter a short prompt, confirm that it responds, and type /bye to exit.

The model name in the code must exactly match the model tag downloaded
in Ollama. Model availability and tags can change; check the Ollama
model library if a tag cannot be found.
Step 6: Run the application
From the project root, with the virtual environment activated:
python -m streamlit run frontend/app.py
Streamlit prints a local URL in the terminal, commonly
http://localhost:8501. Open that address in your browser if it does
not open automatically.
6. How to use the application
1. Start Ollama and ensure the configured model is available.
2. Start Streamlit from the project root.
3. Open the local application in your browser.
4. Upload a PDF, DOCX, PNG, JPG, or JPEG file.
5. Start document processing and wait for extraction and embedding
   generation to finish.
6. Enter a question about the uploaded document in the chat box.
7. Review the answer and compare it with the original document,
   especially for important facts.
8. Ask a more specific follow-up question if the answer is incomplete.
For best results, use clear, text-based English documents first. Test
scanned documents separately to confirm that OCR is working.
7. Accuracy and performance
What "accuracy" means in this project
This system does not have one universal accuracy percentage. Its quality
depends on several separate stages:
1. Extraction accuracy: Was the text read correctly from the PDF,
   DOCX, or image?
2. Retrieval quality: Did FAISS retrieve the passages that contain
   the answer?
3. Answer faithfulness: Did the language model answer using those
   passages without inventing information?
4. Answer completeness: Did the response include all relevant
   details?
5. Citation/page correctness: If page references are shown, do they
   point to the correct source page?
A correct answer requires these stages to work together. For example, if
OCR reads a number incorrectly, the embedding and language model may
faithfully process the wrong number.
Expected strengths
- Text-based PDFs and DOCX files with clear, selectable English text
  are the best starting point.
- Semantic retrieval can find relevant passages even when the question
  does not use exactly the same words as the document.
- Keeping the document content in the retrieval context can reduce
  reliance on the model's general knowledge.
- Local inference can keep document processing and generation on the
  user's machine after the required models and software have been
  downloaded.
Known limitations
- No measured accuracy claim: Do not advertise a percentage such
  as 90%, 95%, or 99% unless it has been measured on a documented test
  set.
- OCR can misread low-resolution scans, skewed pages, handwriting,
  tables, columns, and unusual fonts.
- The MiniLM embedding model is English-focused; multilingual
  documents may have weaker retrieval.
- A small Qwen model may struggle with multi-step reasoning, long
  answers, complex tables, and nuanced questions.
- If only a few chunks are retrieved, the answer may miss information
  located elsewhere in the document.
- If the prompt does not include enough context, the model may give an
  incomplete or unsupported answer.
- The initial prototype uses simple chunking and an in-memory FAISS
  index. It is not yet a production-grade document management system.
- In-memory indexes and Streamlit session data may be lost when the
  app restarts. Persistent storage and robust multi-user separation
  are not included unless separately implemented.
- Large documents and simultaneous model loading can cause high RAM
  use. On an 8 GB machine, close unnecessary applications and process
  smaller files.
- The system should not be treated as a replacement for professional
  review of legal, medical, financial, or other high-stakes documents.
How to measure accuracy properly
Create a test set of questions whose answers are known from the source
documents. For each question, record the expected answer and the page or
passage that supports it.

Evaluate the system using:
  Metric                              What it measures
  Extraction quality                  Whether extracted text matches the
source

  Retrieval Recall@k                  Whether a relevant passage appears
among the top k retrieved chunks

  Retrieval Precision@k               How many of the top k retrieved
chunks are relevant

  Answer correctness                  Whether the response matches the
source-supported answer

  Faithfulness                        Whether claims in the response are
supported by retrieved passages

  Page-reference accuracy             Whether displayed page references
are correct
Response time                       Time from submitting a question to
receiving an answer
Test different document types separately: text PDFs, scanned PDFs, DOCX
files, and images. Include questions about exact facts, numbers, dates,
comparisons, and questions whose answers are not present in the
document.

Report the number of test questions, document types, model versions,
retrieval settings, and evaluation method alongside any accuracy result.
This makes the result reproducible and avoids unsupported claims.
8. Troubleshooting
ModuleNotFoundError: No module named 'backend'
- Run commands from the project root, not from inside frontend or
  backend.
- Confirm that the backend folder exists.
- Add an empty __init__.py file inside backend if needed.
- Start the app using:
python -m streamlit run frontend/app.py
Tesseract executable not found
Check the executable path and update
pytesseract.pytesseract.tesseract_cmd in document_processor.py to
match the actual installation.
Ollama command not recognized
Install Ollama, close old terminals, open a new terminal, and run:
ollama --version
If needed, check that the Ollama installation directory is included in
the Windows PATH.
Ollama reports out of memory
- Close unnecessary applications and browser tabs.
- Restart the computer to free memory.
- Use a smaller model if supported by the project.
- Check Task Manager's Memory page before starting the model.
- Do not assume that a model downloading successfully means it will
  fit in available RAM.
Embedding dimension mismatch
all-MiniLM-L6-v2 produces 384-dimensional vectors. The FAISS index
dimension must also be 384. If the embedding model changes, recreate the
FAISS index and reprocess the documents. Do not mix vectors from
different embedding models in one index.
ONNX or torchvision import messages
The current text-only MiniLM + FAISS + Ollama workflow does not require
torchvision for its core OCR, embedding, retrieval, or generation
functions. However, an installed library may probe optional
dependencies. Read the complete traceback to identify which package is
importing the missing module. Do not install or uninstall packages
blindly; first check the exact package versions and the failing import.
Application opens but answers are poor
- Confirm the document text was extracted correctly.
- Check whether the relevant passage appears in the retrieved context.
- Ask a specific question using terms found in the document.
- Review chunking and top_k settings.
- Check the Ollama model configured in rag_engine.py.
- Reprocess documents after changing the embedding model.
9. Privacy and security
- In local mode, document text, embeddings, and prompts are processed
  by software running on the local computer, provided the application
  has not been modified to call external services.
- Initial installation and model downloads require an internet
  connection.
- Do not commit API keys, passwords, private documents, .venv, or
  generated indexes to a public repository.
- Review .gitignore before pushing the project to GitHub.
- Treat generated answers as suggestions that must be checked against
  the original source.
10. Current prototype versus future improvements
The following are useful future enhancements; do not describe them as
completed unless they have been implemented and tested.
- Token-aware, overlapping chunking.
- Persistent FAISS indexes and SQLite metadata.
- Document removal and re-indexing.
- Per-user workspaces and access controls.
- Better OCR preprocessing for skew, noise, and low contrast.
- Table extraction and layout-aware document parsing.
- Source snippets and reliable page-level citations in every answer.
- Conversation history and document-specific chat sessions.
- Evaluation dataset and automated retrieval/answer-quality tests.
- Support for additional languages and suitable multilingual embedding
  models.
- More capable local LLMs on machines with sufficient memory.
11. Useful commands
Run these from the project root in PowerShell:
# Activate environment
.\.venv\Scripts\Activate.ps1

# Check Python
python --version

# Check installed packages
python -m pip list

# Check Ollama
ollama --version
ollama list

# Run the application
python -m streamlit run frontend/app.py
12. License and acknowledgements
Add a project license before publishing or distributing the repository.
Review the licenses and usage terms of the Python packages, embedding
model, OCR engine, and language model used by your installation.
Maintainer: Add your name or team here.
Project: Intelligent Document AI
Status: Local RAG prototype
