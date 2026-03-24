from src.pipeline.ingestion_pipeline import IngestionPipeline
from src.pipeline.rag_pipeline import RAGPipeline


def main():

    print("Starting PDF RAG System")

    # Build vector database
    ingestion = IngestionPipeline()
    ingestion.run_pipeline()

    # Start Q&A loop
    rag = RAGPipeline()

    while True:

        query = input("\nAsk a question (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        answer = rag.run_pipeline(query)

        print("\nAnswer:\n")
        print(answer)


if __name__ == "__main__":
    main()