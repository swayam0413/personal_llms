# 📄 Local PDF-Based AI Assistant using RAG

A local AI assistant that can read PDF documents and answer user questions using a **Retrieval-Augmented Generation (RAG)** approach.  
The system runs completely **offline**, ensuring **data privacy**, and uses a locally hosted LLM via **Ollama**.

---

## 🚀 Features

- 📄 Ingests and processes multiple PDF documents  
- 🔍 Performs semantic search using vector embeddings  
- 🤖 Generates answers using a local Large Language Model (LLaMA)  
- 💬 Interactive chat interface for user queries  
- 🔒 Fully offline and privacy-preserving  

---

## 🧠 Architecture Overview

1. PDF documents are loaded and split into smaller text chunks  
2. Text chunks are converted into embeddings using Sentence-Transformers  
3. Embeddings are stored and searched using FAISS  
4. Relevant document context is retrieved for each user query  
5. A local LLaMA model generates answers using the retrieved context  

---

## 🛠 Tech Stack

- **Python**
- **LangChain**
- **FAISS**
- **Sentence-Transformers**
- **LLaMA (via Ollama)**
- **Streamlit**
- **PyPDF**

---

## 📁 Project Structure
personal_llms/
│
├── data/ # PDF documents
├── vector_db/ # FAISS index files
├── ingest.py # PDF ingestion & vector creation
├── chat_app.py # Streamlit chat application
└── README.md


Install dependencies
pip install langchain langchain-community langchain-text-splitters
pip install sentence-transformers faiss-cpu pypdf streamlit
pip install tf-keras

Install and pull LLM using Ollama
ollama pull llama3

Ingest PDF Documents
Place all your PDF files inside the data/ folder, then run:
python ingest.py


Run the Application
python -m streamlit run chat_app.py
Open your browser at:
