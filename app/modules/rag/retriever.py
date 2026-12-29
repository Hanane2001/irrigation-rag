from langchain_chroma import Chroma
from langchain_core.documents import Document
from app.core.config import settings
from app.modules.rag.vectorstore import get_vectorstore

def get_retriever():
    vectorstore: Chroma = get_vectorstore()
    return vectorstore.as_retriever(search_type="similarity",
        search_kwargs={
            "k": settings.RETRIEVER_TOP_K
        },
    )

def search_documents(question: str) -> list[Document]:
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")
    retriever = get_retriever()
    return retriever.invoke(question)