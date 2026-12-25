# Aivora – User Manual

## 1. About This Manual

This manual provides step-by-step instructions for installing, configuring, launching, and using Aivora.

It is intended for users who want to interact with documents through the Aivora application.

## 2. Before You Begin

Ensure that the following software is installed on your computer:

| Software | Purpose |
|---|---|
| Python | Runs the application |
| Tesseract OCR | Extracts text from scanned documents |
| Ollama | Runs the local language model |
| Git | Downloads the project repository |

**Recommended hardware:** At least 8 GB RAM, with 16 GB recommended for more comfortable local AI execution.

## 3. First-Time Installation

### Step 1: Download the Project

Clone the repository:

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```powershell
cd Aivora
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

Once activated, the terminal should display `(.venv)`.

### Step 4: Install Required Packages

```powershell
python -m pip install -r requirements.txt
```

Wait until the installation is complete.

### Step 5: Install Tesseract OCR

1. Download the Windows installer for Tesseract OCR.
2. Run the installer.
3. Install the English language data if needed.
4. Complete the installation.
5. Verify the installation using:

```powershell
& "C:\Program Files\Tesseract-OCR\tesseract.exe" --version
```

If a version number appears, Tesseract is installed successfully.

If your installation uses another location, update the executable path in the application configuration.

### Step 6: Install and Configure Ollama

1. Install Ollama.
2. Open PowerShell or Command Prompt.
3. Check whether Ollama is available:

```powershell
ollama --version
```

4. Check installed models:

```powershell
ollama list
```

5. Download the model configured in Aivora if it is not already installed.

For example:

```powershell
ollama pull qwen2.5:0.5b
```

The model name must match the configuration in the application.

## 4. Launching Aivora

Follow these steps whenever you want to use the application:

1. Open the Aivora project folder in VS Code.
2. Open the terminal.
3. Navigate to the project root if necessary.
4. Activate the virtual environment.
5. Ensure Ollama is running.
6. Execute:

```powershell
python -m streamlit run frontend/app.py
```

7. Wait for the application to start.
8. Open the URL displayed in the terminal.

Usually:

```text
http://localhost:8501
```

Aivora will open in your browser.

## 5. Uploading a Document

Aivora supports the following formats in the current planned configuration:

- PDF
- DOCX
- PNG
- JPG
- JPEG

### Upload Procedure

1. Open the Aivora application.
2. Find the document upload section.
3. Click the upload option.
4. Select a document from your computer.
5. Wait for the document to be processed.
6. Check whether the application indicates successful processing.

### What Happens After Upload?

The application performs the following operations:

1. Reads the uploaded file.
2. Extracts text from the document.
3. Uses OCR when text recognition is needed.
4. Splits the extracted content into smaller sections.
5. Generates embeddings.
6. Adds the vectors to the FAISS index.

After processing, the document content is available for retrieval by the question-answering system.

## 6. Asking Questions

Once a document has been processed, you can ask questions about its contents.

### Procedure

1. Locate the chat or question input area.
2. Type your question.
3. Submit the question.
4. Wait for the system to retrieve relevant content.
5. Read the generated response.

### Example

Suppose you upload a document about Machine Learning.

You can ask:

**Basic questions**
- What is Machine Learning?
- What are the main types of Machine Learning?

**Detailed questions**
- Explain supervised learning with examples.
- What are the limitations mentioned in the document?

**Summary questions**
- Summarize this document.
- List the important points from this chapter.

For better results, ask clear questions related to the uploaded content.

## 7. Understanding the Answer

When you submit a question, Aivora:

1. Converts your question into an embedding.
2. Searches the vector database.
3. Retrieves relevant document sections.
4. Sends the retrieved information and question to the local language model.
5. Generates a response.
6. Displays the response in the application.

The answer depends on the quality of the extracted text, retrieved context, and language model.

Always verify important information against the original document.

## 8. Tips for Effective Usage

- Upload clear and readable documents.
- Avoid blurry or low-resolution scanned images.
- Ask specific questions.
- Ensure document processing is complete before asking questions.
- Ask one question at a time when dealing with complex topics.
- Check the original document if the answer is unclear.
- Avoid assuming that every generated answer is completely accurate.

## 9. Troubleshooting Guide

### Application does not open

Check whether the virtual environment is activated and all required packages are installed.

Try:

```powershell
python -m pip install -r requirements.txt
```

### Backend module not found

Ensure you are running the command from the Aivora project root.

```powershell
python -m streamlit run frontend/app.py
```

### Tesseract is not detected

Verify the installation path and ensure the correct executable path is configured in the document processor.

### Ollama connection error

Check whether Ollama is running.

```powershell
ollama list
```

Ensure the configured model is available.

### Model fails to load

This may happen when the computer does not have enough available RAM.

Try:
- Closing unnecessary applications.
- Restarting the computer.
- Using a smaller model supported by your application.

### Application gives incomplete answers

Possible reasons:

- The document text was not extracted correctly.
- OCR made recognition errors.
- Relevant content was not retrieved.
- The question is unclear.
- The local language model has limitations.

Try asking a more specific question and check the original document.

### Application responds slowly

Response time depends on:

- Computer RAM.
- CPU performance.
- Language model size.
- Document size.
- Number of retrieved text sections.

## 10. Data and Privacy

Aivora is designed for local document processing and local language model execution.

However, users should check the application's actual file handling and storage configuration before uploading confidential information. Temporary files, logs, and indexed document data may remain on the computer.

## 11. Closing Aivora

To close the application:

1. Return to the terminal where Streamlit is running.
2. Press `Ctrl + C`.
3. Close the browser tab.

The application will stop running.

To use it again, follow the launching instructions in Section 4.

## 12. Final Note

Aivora is designed to make document information retrieval easier through AI-powered semantic search and question answering.

For reliable results, use clear documents and verify important answers against their original sources.