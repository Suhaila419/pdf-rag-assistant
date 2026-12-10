from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List

class TextChunker:
        """langchains`s RecursiveCharacterTextSplitter is used to split the text into chunks of specified size with specified overlap.

        Args:
            chunk_size (int, optional): _description_. Defaults to 1000.
            chunk_overlap (int, optional): _description_. Defaults to 200.
        """
        def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
            self.splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap
            )

        def chunk_text(self, text: str) -> List[str]:
            return self.splitter.split_text(text)