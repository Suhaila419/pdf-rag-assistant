from langchain_classic.vectorstores import FAISS


class VectorStore:
    """Wrapper around FAISS vectorstore
    """
    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.store =None
    
    def build(self, texts):
        self.store = FAISS.from_texts(texts, embedding=self.embeddings)

    def add_documents(self, documents):
        self.store.add_documents(documents)

    def similarity_search(self, query, k=4):
        """Retrieves the most similar documents to the query from the vectorstore."""
        if self.store is None:
            raise ValueError("Vector store is not built yet. Please build the vector store first.")
        docs = self.store.similarity_search(query, k=k)
        return [doc.page_content for doc in docs]