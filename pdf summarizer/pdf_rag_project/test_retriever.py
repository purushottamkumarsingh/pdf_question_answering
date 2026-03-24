from src.components.retriever import Retriever

retriever = Retriever()

query = "What is machine learning?"

docs = retriever.retrieve_documents(query)

for i, doc in enumerate(docs):
    print("\nDocument", i+1)
    print(doc.page_content)