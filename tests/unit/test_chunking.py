from langchain_core.documents import Document
from app.modules.rag.chunking import split_documents
from app.core.config import settings

def test_split_documents_success():
    document = Document(page_content="Irrigation management. " * 100, metadata={"source": "irrigation.pdf", "page": 1},)
    chunks = split_documents([document])
    assert len(chunks) > 1
    assert all(isinstance(chunk, Document) for chunk in chunks)

def test_split_documents_preserves_metadata():
    document = Document(page_content="Water management. " * 100, metadata={"source": "irrigation.pdf", "page": 3},)
    chunks = split_documents([document])
    for chunk in chunks:
        assert chunk.metadata["source"] == "irrigation.pdf"
        assert chunk.metadata["page"] == 3

def test_split_documents_respects_chunk_size():
    document = Document(page_content="Agricultural irrigation. " * 100,)
    chunks = split_documents([document])
    assert all(
        len(chunk.page_content) <= settings.CHUNK_SIZE
        for chunk in chunks
    )

def test_split_documents_empty():
    result = split_documents([])
    assert result == []