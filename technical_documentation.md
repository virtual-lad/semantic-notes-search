# Technical Documentation

This document provides a technical overview of the **Semantic Notes Search Engine**. It is designed to help technical evaluators, developers, and peers understand the architecture, algorithms, and libraries used to build this system.

## 1. Project Architecture

The system is built using a modular service-oriented architecture without any web frameworks (like Django or Flask). It runs entirely in the terminal using Python.

```text
User Input (CLI) --> Search/Ingest Orchestrator
                          |
                          v
[PDF Parser] --> [Chunker] --> [Embeddings] --> [Vector DB (Chroma)]
```

### Modules Breakdown
- **`cli.py`**: Handles user interactions and input routing.
- **`pdf_parser.py`**: Uses `PyMuPDF` (`fitz`) to extract raw text page-by-page.
- **`chunker.py`**: Implements the chunking logic.
- **`embeddings.py`**: Interfaces with HuggingFace's `sentence-transformers`.
- **`vectordb.py`**: Wraps the `chromadb` client for persistent local storage.
- **`search.py`**: Coordinates the query embedding and database lookup.

## 2. Text Extraction and Chunking

### Extraction
We use **PyMuPDF**, which is known for its speed and accuracy in extracting text from PDFs while generally preserving paragraphs and lines better than older libraries like PyPDF2.

### Chunking
Documents are often too large to be embedded as a single vector. We use a **fixed-size character chunking** strategy with overlap.
- **Chunk Size (500 characters)**: Ensures that the embedding model has enough context to capture the meaning, without diluting the specific facts.
- **Overlap (50 characters)**: Prevents sentences or concepts from being abruptly cut off at the boundary between two chunks. The overlap ensures context bleeds over slightly.

## 3. Embeddings and SentenceTransformers

To perform semantic search, we must convert human language into mathematical vectors (arrays of numbers).

- **Library**: `sentence-transformers`
- **Model**: `all-MiniLM-L6-v2`
- **Why this model?** It creates a 384-dimensional vector representation of the text. It is extremely fast, small in file size (~80MB), and performs remarkably well for general-purpose semantic similarity tasks. It is ideal for local, CPU-based execution.

When text is passed to `model.encode(text)`, it outputs a dense vector. Texts that have similar meanings will be placed closer together in this 384-dimensional vector space.

## 4. Vector Database (ChromaDB)

We use **ChromaDB** as the vector store because it is open-source, runs locally, and requires no external servers or complex setup.

### Workflow
1. **Initialization**: We initialize a `PersistentClient` pointing to a local directory (`chroma_db/`). This ensures our database survives across application restarts.
2. **Collection**: We create a collection named `notes_collection`. We configure the collection to use **Cosine Similarity** (`hnsw:space: cosine`).
3. **Insertion**: When a PDF is ingested, we pass the generated IDs, embeddings, raw text documents, and metadata (filename, page number) directly into the collection.
4. **Querying**: ChromaDB uses HNSW (Hierarchical Navigable Small World) graphs under the hood to perform extremely fast Approximate Nearest Neighbor (ANN) lookups.

## 5. Semantic Search and Cosine Similarity

When a user asks a question:
1. The question is embedded using the exact same `all-MiniLM-L6-v2` model.
2. The question vector is compared against all chunk vectors in ChromaDB.

### Cosine Similarity
ChromaDB calculates the distance between vectors. We specifically use Cosine Distance, which measures the angle between two vectors rather than their magnitude. 
- A cosine distance of `0.0` means the vectors point in the exact same direction (identical meaning).
- A distance of `1.0` means they are orthogonal (unrelated).

In `search.py`, we convert the cosine distance returned by ChromaDB into a percentage score using:
```python
similarity_score = max(0.0, 1.0 - (distance / 2.0))
similarity_percent = round(similarity_score * 100, 2)
```
This provides an intuitive "match percentage" to the end user.
