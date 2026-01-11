import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

st.set_page_config(page_title="Personal LLM", layout="centered")
st.title("📄 Personal PDF Chatbot")

# Load embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load vector database
vectorstore = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# Load local LLM
llm = ChatOllama(
    model="llama3",
    temperature=0
)

# Prompt template
prompt = ChatPromptTemplate.from_template(
    """
    Answer the question using ONLY the context below.
    If the answer is not present, say "I don't know".

    Context:
    {context}

    Question:
    {question}
    """
)

# UI
query = st.text_input("Ask a question from your PDFs:")

if query:
    docs = retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in docs)

    chain = prompt | llm
    response = chain.invoke(
        {"context": context, "question": query}
    )

    st.write("### Answer")
    st.write(response.content)
