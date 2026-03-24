from src.components.data_ingestion import DataIngestion
from src.components.text_splitter import TextSplitter
from src.components.vector_store import VectorStore


# Step 1: Load PDFs
ingestion = DataIngestion()
docs = ingestion.load_documents()

print("Documents loaded:", len(docs))


# Step 2: Split documents
splitter = TextSplitter()
chunks = splitter.split_documents(docs)

print("Chunks created:", len(chunks))


# Step 3: Create vector database
vector_store = VectorStore()

db = vector_store.create_vector_store(chunks)

print("Vector database created successfully")