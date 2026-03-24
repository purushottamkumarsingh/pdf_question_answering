import sys
from langchain_community.embeddings import HuggingFaceEmbeddings

from src.logger import logger
from src.exception import CustomException


class EmbeddingModel:

    def __init__(self):
        try:
            logger.info("Loading embedding model")

            self.embedding_model = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2"
            )

            logger.info("Embedding model loaded successfully")

        except Exception as e:
            raise CustomException(e, sys)

    def get_embedding_model(self):
        return self.embedding_model