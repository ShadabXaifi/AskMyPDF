from src.embeddings import EmbeddingModel
from src.vectorstore import VectorStore
from src.retriever import Retriever
from src.rag_chain import RAGChain
from src.config import VECTOR_DB_DIR
from src.utils import get_document_name


class QueryEngine:

    def __init__(self, pdf_path: str):

        self.pdf_path = pdf_path

        self.chain = None


    def _initialize_chain(self):

        document_name = get_document_name(self.pdf_path)

        persist_directory = VECTOR_DB_DIR / document_name

        embedding_model = EmbeddingModel().get_model()

        vector_db = VectorStore(
            embedding_model=embedding_model,
            persist_directory = str(persist_directory)
        ).load()

        retriever = Retriever(vector_db).get_retriever()

        self.chain = RAGChain(retriever).build()
        

    def ask(self, question: str):

        question = question.strip()
        
        if not question:
                raise ValueError("Question cannot be empty.")

        if self.chain is None:
            self._initialize_chain()

        

        return self.chain.invoke(question)