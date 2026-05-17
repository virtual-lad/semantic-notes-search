# pyrefly: ignore [missing-import]
import fitz  # PyMuPDF
import os

def extract_text_from_pdf(filepath: str) -> list[dict]:
    """
    Extract text from a PDF file page by page.
    
    Args:
        filepath (str): The path to the PDF file.
        
    Returns:
        list[dict]: A list of dictionaries containing page_number and text.
                    Returns an empty list if the file is invalid or unreadable.
    """
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found.")
        return []

    extracted_pages = []
    
    try:
        # Open the PDF file
        with fitz.open(filepath) as doc:
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                text = page.get_text("text").strip()
                
                if text:
                    extracted_pages.append({
                        "page_number": page_num + 1,  # 1-indexed for readability
                        "text": text
                    })
    except Exception as e:
        print(f"Error reading PDF '{filepath}': {e}")
        
    return extracted_pages
