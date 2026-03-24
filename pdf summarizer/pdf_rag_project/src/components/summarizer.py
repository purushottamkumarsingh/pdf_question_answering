import sys

from langchain_ollama import OllamaLLM

from src.logger import logger
from src.exception import CustomException


class Summarizer:

    def __init__(self):

        try:
            logger.info("Loading Ollama model")

            self.llm = OllamaLLM(
                model="llama3"
            )

        except Exception as e:
            raise CustomException(e, sys)

    def generate_answer(self, docs, query):

        try:
            context = "\n".join([doc.page_content for doc in docs])

            prompt = f"""
            Use the following context to answer the question.

            Context:
            {context}

            Question:
            {query}

            Answer:
            """

            response = self.llm.invoke(prompt)

            return response

        except Exception as e:
            raise CustomException(e, sys)