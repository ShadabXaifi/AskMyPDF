from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from src.config import EMBEDDING_MODEL

load_dotenv()

class EmbeddingModel:

    def __init__(self):
        self.embedding_model = GoogleGenerativeAIEmbeddings(
            model = EMBEDDING_MODEL
        )

    def get_model(self):
        return self.embedding_model