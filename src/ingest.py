from src.loader import DocumentLoader
from src.splitter import TextSplitter
from src.embeddings import EmbeddingModel
from src.vectorstore import VectorStore
from src.config import VECTOR_DB_DIR
from src.utils import get_document_name

class DocumentIndexer:

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def index(self):
        
        loader = DocumentLoader(self.pdf_path)
        documents = loader.load()

        splitter = TextSplitter()
        chunks = splitter.split(documents)

        document_name = get_document_name(self.pdf_path)

        persist_directory = VECTOR_DB_DIR / document_name

        embedding_model = EmbeddingModel().get_model()

        vector_store = VectorStore(embedding_model,persist_directory)

        vector_store.create(chunks)

        print("✅ Document indexed successfully.")

