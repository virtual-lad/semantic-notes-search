# Semantic Notes Search Engine

A simple, purely Python-based CLI application that allows you to perform semantic search over your PDF notes, lectures, and assignments using vector embeddings and ChromaDB.

This project was built to demonstrate how vector databases and embeddings work, without the complexity of web frameworks or external APIs.

## Features
- **PDF Ingestion**: Extract text from PDF documents using PyMuPDF.
- **Text Chunking**: Split documents into manageable, overlapping text chunks to preserve context.
- **Local Embeddings**: Generate vector representations using `sentence-transformers` (`all-MiniLM-L6-v2`) locally.
- **Vector Database**: Store and retrieve chunks using ChromaDB as the underlying vector store.
- **Semantic Search**: Ask natural language questions and find the most semantically relevant notes.

## Architecture Overview
The system relies on a clean, modular structure:
1. `cli.py`: The main entry point and interactive menu.
2. `services/pdf_parser.py`: Reads raw text from PDFs.
3. `services/chunker.py`: Splits text into fixed-size strings with overlap.
4. `services/embeddings.py`: Handles vector generation.
5. `services/vectordb.py`: Handles storage and retrieval via ChromaDB.
6. `services/search.py`: Orchestrates queries and returns formatted matches.

## Installation

1. Clone or download this repository.
2. Navigate into the project folder:
   ```bash
   cd semantic-notes-search
   ```
3. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Start the CLI application by running:
```bash
python cli.py
```

### Main Menu Options

1. **Ingest PDF**: You will be prompted to enter the path to a PDF file. The system will parse it, chunk it, embed it, and save it to the vector database. (You can place your files in the `documents/` folder for convenience).
2. **List documents**: See which PDFs have already been ingested into the system.
3. **Search notes**: Type a natural language question (e.g., "What is a TCP handshake?"). The system will embed your query and return the top 3 most relevant chunks from your documents, along with their source file, page number, and similarity score.
4. **Reset database**: Clear the local ChromaDB database entirely.
5. **Exit**: Close the program.

## Example Workflow

1. Move your PDF (e.g., `Computer_Networks.pdf`) into the `documents/` folder.
2. Run `python cli.py`.
3. Select **Option 1 (Ingest PDF)** and type `documents/Computer_Networks.pdf`.
4. Wait for the ingestion to finish.
5. Select **Option 3 (Search notes)** and ask a question: *Explain the TCP three-way handshake.*
6. Read the relevant notes returned!

---
*Created for a university semester project focused on vector databases and semantic search.*
