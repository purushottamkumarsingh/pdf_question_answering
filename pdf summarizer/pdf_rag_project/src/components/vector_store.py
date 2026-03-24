import sys
import os
import pickle

from langchain_community.vectorstores import FAISS

from src.logger import logger
from src.exception import CustomException
from src.components.embedding import EmbeddingModel


class VectorStore:

    def __init__(self, save_path="artifacts/vector_store"):
        self.save_path = save_path
        os.makedirs(self.save_path, exist_ok=True)

    def create_vector_store(self, documents):

        try:
            logger.info("Creating vector store")

            embedding_model = EmbeddingModel().get_embedding_model()

            vector_db = FAISS.from_documents(
                documents,
                embedding_model
            )

            vector_db.save_local(self.save_path)

            logger.info("Vector store created successfully")

            return vector_db

        except Exception as e:
            raise CustomException(e, sys)