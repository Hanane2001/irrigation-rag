from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings
from app.modules.rag.prompts import RAG_PROMPT, SYSTEM_INSTRUCTION
from app.modules.rag.retriever import search_documents

def get_llm() -> ChatGroq:
    return ChatGroq(model=settings.GROQ_MODEL, api_key=settings.GROQ_API_KEY, temperature=0,)

def format_documents(documents) -> str:
    formatted_documents = []
    for document in documents:
        source = document.metadata.get("source", "Unknown")
        page = document.metadata.get("page", "Unknown")
        formatted_documents.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content:\n{document.page_content}"
        )
    return "\n\n---\n\n".join(formatted_documents)


def answer_question(question: str) -> dict:
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")
    documents = search_documents(question)
    if not documents:
        return {
            "answer": "No relevant information was found in the documents.",
            "sources": [],
        }
    context = format_documents(documents)
    chain = RAG_PROMPT | get_llm() | StrOutputParser()
    answer = chain.invoke(
        {
            "instruction": SYSTEM_INSTRUCTION,
            "context": context,
            "question": question.strip(),
        }
    )
    sources = [
        {
            "source": document.metadata.get("source"),
            "page": document.metadata.get("page"),
        }
        for document in documents
    ]

    return {
        "answer": answer,
        "sources": sources,
    }
