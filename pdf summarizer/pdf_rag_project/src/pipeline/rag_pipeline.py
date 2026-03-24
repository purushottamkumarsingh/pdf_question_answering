import sys

from src.logger import logger
from src.exception import CustomException

from src.components.retriever import Retriever
from src.components.summarizer import Summarizer


class RAGPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.summarizer = Summarizer()

    def run_pipeline(self, query):

        try:
            logger.info("Running RAG pipeline")

            # Retrieve relevant documents
            docs = self.retriever.retrieve_documents(query)

            # Generate answer
            answer = self.summarizer.generate_answer(docs, query)

            return answer

        except Exception as e:
            raise CustomException(e, sys)