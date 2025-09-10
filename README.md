# Document Intelligence Assistant

A Retrieval-Augmented Generation (RAG) system built with LangChain. Upload a PDF document and ask questions to get accurate answers sourced directly from the text.

## Features

- **PDF Processing**: Extracts and processes text from uploaded PDF files.
- **Semantic Search**: Finds relevant content using ChromaDB vector storage.
- **AI-Powered Q&A**: Uses OpenAI's GPT model to generate answers based on the document context.
- **Web Interface**: Simple and intuitive UI built with Streamlit.

## Technology Stack

- **Python**
- **LangChain**
- **OpenAI API** (GPT-3.5-turbo)
- **ChromaDB** (Vector store)
- **Streamlit** (Web framework)
- **HuggingFace Embeddings** (sentence-transformers/all-MiniLM-L6-v2)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/ANGELROSEBENNY/document-ai-assistant.git
cd document-ai-assistant
Install required dependencies:

bash
pip install -r requirements.txt
Set up environment variables:

Create a .env file

Add your API keys:

text
OPENAI_API_KEY=your_openai_api_key_here
Usage
Run the application:

bash
streamlit run app.py
Open your browser and go to http://localhost:8501

Upload a PDF document

Ask questions about the document content

How It Works
Document Loading: PDFs are loaded and text is extracted

Text Splitting: Content is split into manageable chunks

Vector Embeddings: Text converted to numerical representations

Similarity Search: Finds most relevant text for each query

Answer Generation: GPT model generates answers using relevant context

Project Structure
text
document-ai-assistant/
├── app.py                 # Main application file
├── .gitignore            # Files to ignore in git
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── .env                 # Environment variables (not in git)

Note
This project requires an OpenAI API key. Make sure you have sufficient credits and never expose your API key in version control.



⭐ Star this repository if you find it helpful!

