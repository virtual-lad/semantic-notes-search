# Non-Technical Documentation

## What is this project?

The **Semantic Notes Search Engine** is a tool that acts like a highly intelligent search bar for your PDF documents, lectures, and assignments. Instead of just looking for exact words, it understands the *meaning* behind what you are asking and finds the exact paragraphs in your notes that answer your question.

## Semantic Search vs. Keyword Search

### Traditional Keyword Search (e.g., Ctrl+F)
If you search for the word "Automobile" in a PDF, a keyword search will *only* find the exact word "Automobile". If your notes talk about "Cars", "Vehicles", or "Transportation", a keyword search will miss them completely. It only knows how to match letters.

### Semantic Search (Our System)
Semantic search understands concepts. If you search for "Automobile", the system understands the meaning of the word. It will successfully retrieve notes that mention "Cars" or "Vehicles", even if the word "Automobile" is never actually written in the document.

Furthermore, you can ask full questions like, *"How does a computer connect to a network?"* and it will find the section of your notes explaining "TCP Handshakes" or "IP Addresses".

## How does it work? (The simple version)

1. **Reading**: You give the system a PDF. It reads the whole thing, page by page.
2. **Chunking**: It chops the book up into small paragraphs so it can digest the information better.
3. **Embeddings (The Magic)**: It uses an Artificial Intelligence model to turn every paragraph into a mathematical coordinate on a giant invisible map. Paragraphs that talk about similar things are placed very close to each other on this map.
4. **Searching**: When you type a question, the system turns your question into a coordinate on the same map. It then simply looks around to see which paragraphs are standing closest to your question, and gives those back to you as the answer!

## Real-World Applications

This technology is the foundation of many modern AI applications. 
- **Customer Support**: Companies use it so chatbots can instantly find the right answers in massive company instruction manuals.
- **Legal and Medical**: Lawyers and doctors use semantic search to find relevant case laws or medical journals without needing to know the exact legal jargon used in the texts.
- **RAG (Retrieval-Augmented Generation)**: It is the first step in building systems like custom ChatGPTs that can talk to your private documents.

## Benefits for Students

- **Save Time**: No more manually scrolling through 10 different lecture slide PDFs trying to find where the professor mentioned a specific topic.
- **Better Studying**: You can ask conceptual questions to your own notes while studying for exams, instantly pulling up the exact page you need to review.
- **Privacy**: Because this runs completely locally on your computer, your private university notes are never uploaded to the internet or sent to companies like OpenAI or Google.
