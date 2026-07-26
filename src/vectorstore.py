from pathlib import Path
from langchain_chroma import Chroma

class VectorStore:

    def __init__(self, embedding_model, persist_directory):
        self.embedding_model = embedding_model
        self.persist_directory = persist_directory

    def create(self, documents):

        Path(self.persist_directory).mkdir(
            parents=True,
            exist_ok=True
        )

        vector_db = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory= self.persist_directory
        )
        return vector_db

    def load(self):

        database_path = Path(self.persist_directory)

        if (
            not database_path.exists()
            or
            not any(database_path.iterdir())
        ):
            raise FileNotFoundError(
                "No indexed document found. Please upload and index a PDF first."
            )


        return Chroma(
        persist_directory=self.persist_directory,
        embedding_function=self.embedding_model
        )