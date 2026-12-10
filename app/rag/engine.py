
from app.core.config import (
    PDF_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL_NAME,
    TOP_K
)

from app.rag.loader import PDFLoader
from app.rag.chunker import TextChunker
from app.rag.vectorstore import VectorStore
from app.rag.embeddings import EmbeddingsModel

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage


class RAGEngine:
    """Singleton-style RAG Engine."""

    def __init__(self):
        self.vector_store = None
        self.llm = None
        self._initialize()

    def _initialize(self):
        """Load PDF, chunk it, and build the vector store."""

        load_dotenv()

        text = PDFLoader(PDF_PATH).load()

        chunks = TextChunker(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        ).chunk_text(text)

        embeddings = EmbeddingsModel(
            EMBEDDING_MODEL_NAME
        ).get_model()

        self.vector_store = VectorStore(embeddings)
        self.vector_store.build(chunks)

        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0
        )

    def generate_answer(self, query: str) -> str:

        # Step 1: Retrieve relevant documents
        relevant_docs = self.vector_store.similarity_search(
            query,
            k=TOP_K
        )

        # Step 2: Prepare context
        context = "\n".join(
            doc.page_content if hasattr(doc, "page_content") else str(doc)
            for doc in relevant_docs
        )

        # Step 3: Prepare messages
        messages = [
            SystemMessage(
                content="""You are a helpful assistant.
                Answer using only the provided context.
                If the answer is not present in the context,
                respond with "I don't know"."""
            ),
            HumanMessage(
                content=f"""
                Context:
                {context}

                Question:
                {query}
                """
            )
        ]

        # Step 4: Generate answer
        response = self.llm.invoke(messages)

        return response.content
