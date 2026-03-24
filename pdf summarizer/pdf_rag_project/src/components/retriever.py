import sys

from langchain_community.vectorstores import FAISS

from src.logger import logger
from src.exception import CustomException
from src.components.embedding import EmbeddingModel


class Retriever:

    def __init__(self, vector_path="artifacts/vector_store"):
        self.vector_path = vector_path

    def load_vector_store(self):

        try:
            logger.info("Loading vector database")

            embedding_model = EmbeddingModel().get_embedding_model()

            db = FAISS.load_local(
                self.vector_path,
                embedding_model,
                allow_dangerous_deserialization=True
            )

            return db

        except Exception as e:
            raise CustomException(e, sys)

    def retrieve_documents(self, query):

        try:
            db = self.load_vector_store()

            docs = db.similarity_search(query, k=3)

            logger.info("Documents retrieved successfully")

            return docs

        except Exception as e:
            raise CustomException(e, sys)