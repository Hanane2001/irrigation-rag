from pathlib import Path
import hashlib
from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.core.config import settings
from app.modules.rag.embeddings import get_embeddings

def get_vectorstore() -> Chroma:
    persist_directory = Path(settings.CHROMA_PERSIST_DIRECTORY)
    persist_directory.mkdir(parents=True, exist_ok=True)
    return Chroma(collection_name=settings.COLLECTION_NAME, embedding_function=get_embeddings(), persist_directory=str(persist_directory),)

def index_documents(chunks: list[Document]) -> Chroma:
    if not chunks:
        raise ValueError("No document chunks to index.")
    vectorstore = get_vectorstore()
    ids = []
    for chunk in chunks:
        unique_content = (
            f"{chunk.metadata.get('source', '')}|"
            f"{chunk.metadata.get('page', '')}|"
            f"{chunk.page_content}"
        )
        document_id = hashlib.sha256(unique_content.encode("utf-8")).hexdigest()
        ids.append(document_id)
    vectorstore.add_documents(documents=chunks,ids=ids,)
    return vectorstore