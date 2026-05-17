def chunk_text(pages: list[dict], filename: str, chunk_size: int = 500, chunk_overlap: int = 50) -> list[dict]:
    """
    Split extracted text from pages into fixed-size chunks with optional overlap.
    
    Args:
        pages (list[dict]): List of dictionaries with 'page_number' and 'text'.
        filename (str): The name of the source document.
        chunk_size (int): The maximum number of characters per chunk.
        chunk_overlap (int): The number of characters to overlap between chunks.
        
    Returns:
        list[dict]: A list of chunks with metadata (text, page_number, filename).
    """
    chunks = []
    
    for page in pages:
        text = page["text"]
        page_num = page["page_number"]
        
        # Simple character-based chunking
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + chunk_size
            chunk_str = text[start:end].strip()
            
            if chunk_str:
                chunks.append({
                    "text": chunk_str,
                    "page_number": page_num,
                    "filename": filename
                })
            
            # Move the start pointer forward, accounting for overlap
            # If we've reached or passed the end, we break
            if end >= text_length:
                break
                
            start = end - chunk_overlap
            
    return chunks
