from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingsModel:
    """Wrapper around Sententransformer embeddings
    """
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.embeddings = HuggingFaceEmbeddings(model_name=model_name)

    def embed_documents(self, text: str):
        return self.embeddings.embed_documents(text)
    
    def embed_query(self, text: str):
        return self.embeddings.embed_query(text)
    
    def get_model(self):
        return self.embeddings