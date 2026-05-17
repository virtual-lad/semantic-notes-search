import chromadb
from chromadb.config import Settings
import os

# Directory to store the ChromaDB database
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "chroma_db")
COLLECTION_NAME = "notes_collection"

def get_db_client():
    """Initialize and return the ChromaDB client."""
    # Ensure the DB path exists
    os.makedirs(DB_PATH, exist_ok=True)
    
    # Use PersistentClient to save data to disk
    client = chromadb.PersistentClient(path=DB_PATH)
    return client

def get_or_create_collection():
    """Get the notes collection, or create it if it doesn't exist."""
    client = get_db_client()
    # Create collection with cosine similarity space
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )
    return collection

def insert_chunks(chunks: list[dict], embeddings: list[list[float]]):
    """
    Insert text chunks and their embeddings into ChromaDB.
    
    Args:
        chunks (list[dict]): The metadata and text for each chunk.
        embeddings (list[list[float]]): The vector embeddings for each chunk.
    """
    if not chunks or not embeddings:
        return
        
    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings must match.")
        
    collection = get_or_create_collection()
    
    # Prepare data for insertion
    ids = []
    documents = []
    metadatas = []
    
    for i, chunk in enumerate(chunks):
        # Create a unique ID for each chunk based on filename, page, and index
        chunk_id = f"{chunk['filename']}_p{chunk['page_number']}_{i}"
        
        ids.append(chunk_id)
        documents.append(chunk["text"])
        metadatas.append({
            "filename": chunk["filename"],
            "page_number": chunk["page_number"]
        })
        
    # Insert into ChromaDB
    # We provide the embeddings directly so ChromaDB doesn't try to use its default embedding function
    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

def search_similar_chunks(query_embedding: list[float], top_k: int = 5) -> dict:
    """
    Search for chunks similar to the query embedding.
    
    Args:
        query_embedding (list[float]): The vector embedding of the user's query.
        top_k (int): The number of results to return.
        
    Returns:
        dict: The raw results from ChromaDB query.
    """
    collection = get_or_create_collection()
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    
    return results

def get_all_document_names() -> set[str]:
    """Retrieve a list of all unique documents ingested so far."""
    collection = get_or_create_collection()
    
    # Get all items from the collection (can be slow for very large datasets, 
    # but fine for a simple project)
    try:
        data = collection.get(include=["metadatas"])
        if not data or "metadatas" not in data or not data["metadatas"]:
            return set()
            
        filenames = {meta["filename"] for meta in data["metadatas"] if "filename" in meta}
        return filenames
    except Exception:
        return set()

def reset_database():
    """Delete the collection and all its data."""
    client = get_db_client()
    try:
        client.delete_collection(name=COLLECTION_NAME)
        print(f"Collection '{COLLECTION_NAME}' successfully deleted.")
    except ValueError:
        print(f"Collection '{COLLECTION_NAME}' does not exist.")
