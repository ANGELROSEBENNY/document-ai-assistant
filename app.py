# app.py

# Import all the necessary tools
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
import streamlit as st
from dotenv import load_dotenv
import os

# Load our secret API key from the .env file
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Set up the simple web interface
st.title("📄 My Document Intelligence Assistant")
st.write("Upload a PDF and ask me anything about it!")

# Step 1: User uploads a PDF
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    # Save the uploaded file temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Step 2: Load the PDF document
    st.write("📂 Loading and processing your document...")
    loader = PyPDFLoader("temp.pdf")
    pages = loader.load_and_split()

    # Step 3: Split the text into manageable chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,  # Split text into chunks of 1000 characters
        chunk_overlap=200   # Each chunk overlaps by 200 characters for context
    )
    texts = text_splitter.split_documents(pages)

    # Step 4: Create Embeddings and store them in the Vector Database (Chroma)
    embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
    db = Chroma.from_documents(texts, embeddings)

    # Step 5: Create the "RetrievalQA" chain (The brain of the operation)
    # This chain does: Your Question -> finds relevant text -> sends to GPT -> gets answer
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", openai_api_key=openai_api_key, temperature=0)
    qa_chain = RetrievalQA.from_chain_type(llm, retriever=db.as_retriever())

    st.success("✅ Document processed! You can now ask questions.")

    # Step 6: The user asks a question
    question = st.text_input("Type your question here:")
    
    if question:
        st.write("🤔 Thinking...")
        # Get the answer from the chain
        answer = qa_chain.run(question)
        st.write("💡 Answer:", answer)