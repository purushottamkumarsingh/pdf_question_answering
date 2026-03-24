import sys
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.logger import logger
from src.exception import CustomException


class TextSplitter:

    def __init__(self, chunk_size=500, chunk_overlap=50):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def split_documents(self, documents):

        try:
            logger.info("Splitting documents")

            chunks = self.splitter.split_documents(documents)

            logger.info(f"{len(chunks)} chunks created")

            return chunks

        except Exception as e:
            raise CustomException(e, sys)