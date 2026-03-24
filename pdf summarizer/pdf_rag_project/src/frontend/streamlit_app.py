import streamlit as st
import sys
import os

# Fix path (more reliable)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
sys.path.insert(0, ROOT_DIR)

from src.pipeline.ingestion_pipeline import IngestionPipeline
from src.pipeline.rag_pipeline import RAGPipeline

st.set_page_config(
    page_title="PDF AI Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI PDF Reader")
st.markdown("Ask questions from your PDF documents")

# Sidebar
st.sidebar.header("Upload PDF")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    os.makedirs("data/pdf", exist_ok=True)
    save_path = f"data/pdf/{uploaded_file.name}"

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.sidebar.success("PDF uploaded successfully")

    if st.sidebar.button("Process PDF"):

        with st.spinner("Processing PDF..."):

            ingestion = IngestionPipeline()
            ingestion.run_pipeline()

            st.session_state["processed"] = True

        st.sidebar.success("PDF processed successfully")

# Chat section
st.subheader("Ask Questions")

if "processed" not in st.session_state:
    st.warning("Please upload and process a PDF first")

else:
    query = st.text_input("Enter your question")

    if st.button("Get Answer"):

        with st.spinner("Generating answer..."):

            rag = RAGPipeline()
            answer = rag.run_pipeline(query)

        st.success("Answer")
        st.write(answer)