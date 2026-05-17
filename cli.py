import os
import sys

from services.pdf_parser import extract_text_from_pdf
from services.chunker import chunk_text
from services.embeddings import generate_embeddings_batch
from services.vectordb import insert_chunks, get_all_document_names, reset_database
from services.search import perform_search, display_search_results

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_menu():
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("   SEMANTIC NOTES SEARCH ENGINE")
    print("=" * 50)
    print("1. Ingest PDF")
    print("2. List documents")
    print("3. Search notes")
    print("4. Reset database")
    print("5. Exit")
    print("=" * 50)

def handle_ingest_pdf():
    """Handle the PDF ingestion workflow."""
    print("\n--- Ingest PDF ---")
    filepath = input("Enter the path to the PDF file: ").strip()
    
    if not filepath.lower().endswith('.pdf'):
        print("Error: Please provide a valid .pdf file.")
        return
        
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found.")
        return
        
    filename = os.path.basename(filepath)
    
    # Check if already ingested (optional, but good for UX)
    existing_docs = get_all_document_names()
    if filename in existing_docs:
        print(f"Note: '{filename}' has already been ingested.")
        choice = input("Do you want to re-ingest it? (y/n): ").strip().lower()
        if choice != 'y':
            return
            
    print(f"\n1. Extracting text from {filename}...")
    pages = extract_text_from_pdf(filepath)
    
    if not pages:
        print("Failed to extract text or the PDF is empty.")
        return
        
    print(f"   Successfully extracted {len(pages)} pages.")
    
    print("2. Chunking text...")
    # Using default 500 chars size, 50 overlap
    chunks = chunk_text(pages, filename)
    print(f"   Created {len(chunks)} chunks.")
    
    if not chunks:
        print("No chunks created. Aborting ingestion.")
        return
        
    print("3. Generating embeddings (this may take a moment)...")
    texts_to_embed = [chunk['text'] for chunk in chunks]
    
    try:
        embeddings = generate_embeddings_batch(texts_to_embed)
        print("   Embeddings generated successfully.")
    except Exception as e:
        print(f"   Error generating embeddings: {e}")
        return
        
    print("4. Storing in Vector Database...")
    try:
        insert_chunks(chunks, embeddings)
        print("\n✅ Ingestion complete! The document is ready for semantic search.")
    except Exception as e:
        print(f"\n❌ Error storing chunks in the database: {e}")

def handle_list_documents():
    """Display all ingested documents."""
    print("\n--- Ingested Documents ---")
    filenames = get_all_document_names()
    
    if not filenames:
        print("No documents have been ingested yet.")
    else:
        for i, fname in enumerate(sorted(filenames), 1):
            print(f"{i}. {fname}")

def handle_search():
    """Handle the semantic search workflow."""
    print("\n--- Semantic Search ---")
    
    # Quick check if there are any documents
    if not get_all_document_names():
        print("Warning: The database is empty. Please ingest a PDF first.")
        return
        
    query = input("Enter your search query: ").strip()
    
    if not query:
        print("Query cannot be empty.")
        return
        
    print("\nSearching...")
    results = perform_search(query, top_k=3)
    display_search_results(results)

def handle_reset_db():
    """Reset the vector database."""
    print("\n--- Reset Database ---")
    print("WARNING: This will delete all stored documents and embeddings.")
    choice = input("Are you sure you want to proceed? (yes/no): ").strip().lower()
    
    if choice == 'yes':
        reset_database()
    else:
        print("Reset cancelled.")

def main():
    """Main entry point for the CLI application."""
    clear_screen()
    print("Loading Semantic Notes Search Engine...")
    print("(Initializing embedding models... please wait)")
    
    # We do a dummy import here just to make sure the model loads at startup
    # and provides feedback to the user, since the first load takes a few seconds.
    from services.embeddings import model 
    
    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            handle_ingest_pdf()
        elif choice == '2':
            handle_list_documents()
        elif choice == '3':
            handle_search()
        elif choice == '4':
            handle_reset_db()
        elif choice == '5':
            print("\nExiting Semantic Notes Search Engine. Goodbye!\n")
            sys.exit(0)
        else:
            print("\nInvalid option. Please try again.")

if __name__ == "__main__":
    # Ensure we run from the project root if possible, or relative paths will work
    # as long as we use __file__ in the services.
    main()
