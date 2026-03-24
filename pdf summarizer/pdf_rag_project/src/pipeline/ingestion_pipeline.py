import sys

from src.logger import logger
from src.exception import CustomException

from src.components.data_ingestion import DataIngestion
from src.components.text_splitter import TextSplitter
from src.components.vector_store import VectorStore


class IngestionPipeline:

    def __init__(self):
        self.ingestion = DataIngestion()
        self.splitter = TextSplitter()
        self.vector_store = VectorStore()

    def run_pipeline(self):

        try:
            logger.info("Starting ingestion pipeline")

            # Step 1: Load documents
            docs = self.ingestion.load_documents()
            print("Documents loaded:", len(docs))

            # Step 2: Split documents
            chunks = self.splitter.split_documents(docs)
            print("Chunks created:", len(chunks))

            # Step 3: Create vector database
            self.vector_store.create_vector_store(chunks)

            print("Vector database created successfully")

            logger.info("Ingestion pipeline completed")

        except Exception as e:
            raise CustomException(e, sys)