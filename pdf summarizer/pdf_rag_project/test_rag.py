from src.components.retriever import Retriever
from src.components.summarizer import Summarizer

query = "What is machine database management system?"

retriever = Retriever()
docs = retriever.retrieve_documents(query)

print("\nRetrieved Documents:\n")

for i, doc in enumerate(docs):
    print(f"\nDocument {i+1}")
    print(doc.page_content[:300])   # show first 300 characters

summarizer = Summarizer()

answer = summarizer.generate_answer(docs, query)

print("\nFinal Answer:\n")
print(answer)