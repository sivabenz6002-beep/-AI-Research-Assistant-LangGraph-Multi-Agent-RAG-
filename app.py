import streamlit as st
import tempfile
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag import create_vectorstore, get_retriever
from graph import build_graph

load_dotenv()

st.title("🧠 AI Research Assistant (LangGraph)")

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    loader = PyPDFLoader(tmp_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)

    st.session_state.vectorstore = create_vectorstore(chunks)
    st.success("PDF processed!")

query = st.text_input("Ask a question")

if query and st.session_state.vectorstore:
    retriever = get_retriever(st.session_state.vectorstore)

    graph = build_graph()

    result = graph.invoke({
        "question": query,
        "retriever": retriever
    })

    st.subheader("📌 Answer")
    st.write(result["answer"])

    st.subheader("🧠 Agent Flow")
    st.write(result)