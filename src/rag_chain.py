from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain.chat_models import init_chat_model
from src.prompt import prompt
from src.config import CHAT_MODEL , TEMPERATURE

class RAGChain:

    def __init__(self, retriever):
        self.retriever = retriever

        self.llm = init_chat_model(
            model = CHAT_MODEL,
            temperature = TEMPERATURE
        )

    def build(self):

        chain = (
            {
                "context": self.retriever,
                "question": RunnablePassthrough()
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )

        return chain