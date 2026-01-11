import os
from langchain_community.document_loaders import PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DATA_DIR = "data"
VECTOR_DIR = "vector_db"

print("📂 Checking data directory...")

if not os.path.exists(DATA_DIR):
    raise FileNotFoundError("❌ 'data' folder not found")

pdf_files = [f for f in os.listdir(DATA_DIR) if f.endswith(".pdf")]

print(f"📄 Found {len(pdf_files)} PDF(s)")

if len(pdf_files) == 0:
    raise ValueError("❌ No PDFs found inside 'data/' folder")

docs = []

for file in pdf_files:
    print(f"➡️ Loading {file}")
    loader = PyPDFLoader(os.path.join(DATA_DIR, file))
    docs.extend(loader.load())

print(f"📑 Total pages loaded: {len(docs)}")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(docs)
print(f"✂️ Total chunks created: {len(chunks)}")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("🧠 Creating FAISS index...")
vectorstore = FAISS.from_documents(chunks, embeddings)

vectorstore.save_local(VECTOR_DIR)

print("✅ FAISS index saved successfully")
