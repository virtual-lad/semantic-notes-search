from .embeddings import generate_embedding
from .vectordb import search_similar_chunks

def perform_search(query: str, top_k: int = 3) -> list[dict]:
    """
    Perform a semantic search for the given natural language query.
    
    Args:
        query (str): The user's search query.
        top_k (int): Number of top matches to return.
        
    Returns:
        list[dict]: A list of dictionaries containing formatted search results.
    """
    if not query.strip():
        print("Empty query provided.")
        return []
        
    try:
        # Step 1: Embed the user's query
        query_vector = generate_embedding(query)
        
        # Step 2: Search the vector database
        results = search_similar_chunks(query_vector, top_k=top_k)
        
        # Step 3: Format the results
        formatted_results = []
        
        if not results or not results['documents'] or not results['documents'][0]:
            return []
            
        # ChromaDB returns lists of lists because it supports batch querying
        # We only sent one query, so we look at index 0
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        distances = results['distances'][0]
        
        for i in range(len(documents)):
            # Convert cosine distance to a similarity percentage
            # Cosine distance ranges from 0 to 2, where 0 is identical
            # A simple conversion: similarity = 1 - (distance / 2)
            distance = distances[i]
            similarity_score = max(0.0, 1.0 - (distance / 2.0))
            similarity_percent = round(similarity_score * 100, 2)
            
            formatted_results.append({
                "text": documents[i],
                "filename": metadatas[i]["filename"],
                "page_number": metadatas[i]["page_number"],
                "similarity": similarity_percent
            })
            
        return formatted_results
        
    except Exception as e:
        print(f"Search failed: {e}")
        return []

def display_search_results(results: list[dict]):
    """
    Pretty print the search results to the console.
    """
    if not results:
        print("\nNo matching results found in the database.")
        print("Make sure you have ingested some documents first.")
        return
        
    print(f"\nFound {len(results)} relevant chunks:\n")
    print("=" * 60)
    
    for i, res in enumerate(results, 1):
        print(f"[Match {i}]")
        print(f"Source: {res['filename']}")
        print(f"Page: {res['page_number']}")
        print(f"Similarity: {res['similarity']}%")
        print("-" * 30)
        print(f"{res['text']}")
        print("=" * 60)
