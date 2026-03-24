import sys
from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader

from src.logger import logger
from src.exception import CustomException


class DataIngestion:

    def __init__(self, pdf_path="data/pdf"):
        self.pdf_path = pdf_path

    def load_documents(self):
        try:
            logger.info("Loading PDF documents")

            loader = DirectoryLoader(
                self.pdf_path,
                glob="*.pdf",
                loader_cls=PyMuPDFLoader
            )

            documents = loader.load()

            logger.info(f"{len(documents)} documents loaded")

            return documents

        except Exception as e:
            raise CustomException(e, sys)