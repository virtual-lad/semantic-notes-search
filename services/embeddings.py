from sentence_transformers import SentenceTransformer

# Load the model once when the module is imported
# all-MiniLM-L6-v2 is a great balance of performance and speed for semantic search
try:
    model = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Error loading SentenceTransformer model: {e}")
    model = None

def generate_embedding(text: str) -> list[float]:
    """
    Generate a vector embedding for a given string of text.
    
    Args:
        text (str): The input text to embed.
        
    Returns:
        list[float]: The generated embedding vector as a list of floats.
    """
    if model is None:
        raise RuntimeError("Embedding model is not loaded.")
        
    # Generate and return the embedding as a list
    embedding = model.encode(text)
    return embedding.tolist()

def generate_embeddings_batch(texts: list[str]) -> list[list[float]]:
    """
    Generate vector embeddings for a list of strings efficiently.
    
    Args:
        texts (list[str]): A list of input texts.
        
    Returns:
        list[list[float]]: A list of generated embedding vectors.
    """
    if model is None:
        raise RuntimeError("Embedding model is not loaded.")
        
    embeddings = model.encode(texts)
    return [emb.tolist() for emb in embeddings]
