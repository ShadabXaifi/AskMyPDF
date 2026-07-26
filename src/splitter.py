from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import CHUNK_SIZE , CHUNK_OVERLAP

class TextSplitter:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

    def split(self, documents):
        return self.splitter.split_documents(documents)

