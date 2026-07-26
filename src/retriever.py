from src.config import SEARCH_TYPE , TOP_K_RESULTS

class Retriever:

    def __init__(self, vector_db):
        self.vector_db = vector_db

    def get_retriever(self):

        retriever = self.vector_db.as_retriever(
            search_type = SEARCH_TYPE,
            search_kwargs={
                "k": TOP_K_RESULTS
            }
        )

        return retriever