import hashlib
from unittest.mock import MagicMock, patch
import pytest
from langchain_core.documents import Document
from app.modules.rag.vectorstore import get_vectorstore, index_documents
from app.core.config import settings

@patch("app.modules.rag.vectorstore.get_embeddings")
@patch("app.modules.rag.vectorstore.Chroma")
def test_get_vectorstore(mock_chroma, mock_embeddings, tmp_path):
    with patch.object(settings, "CHROMA_PERSIST_DIRECTORY", str(tmp_path / "chroma_test"),):
        result = get_vectorstore()
    mock_embeddings.assert_called_once()
    mock_chroma.assert_called_once_with(collection_name=settings.COLLECTION_NAME, embedding_function=mock_embeddings.return_value, persist_directory=str(tmp_path / "chroma_test"),)
    assert result == mock_chroma.return_value

def test_index_documents_empty():
    with pytest.raises(ValueError, match="No document chunks to index"):
        index_documents([])

@patch("app.modules.rag.vectorstore.get_vectorstore")
def test_index_documents_success(mock_get_vectorstore):
    mock_vectorstore = MagicMock()
    mock_get_vectorstore.return_value = mock_vectorstore
    chunks = [
        Document(page_content="Irrigation water management.", metadata={"source": "guide.pdf", "page": 1},),
        Document(page_content="Agricultural water efficiency.", metadata={"source": "guide.pdf", "page": 2},),
    ]
    result = index_documents(chunks)
    expected_ids = [
        hashlib.sha256(b"guide.pdf|1|Irrigation water management.").hexdigest(),
        hashlib.sha256(b"guide.pdf|2|Agricultural water efficiency.").hexdigest(),
    ]
    mock_get_vectorstore.assert_called_once()
    mock_vectorstore.add_documents.assert_called_once_with(documents=chunks, ids=expected_ids,)
    assert result == mock_vectorstore

@patch("app.modules.rag.vectorstore.get_vectorstore")
def test_index_documents_returns_unique_ids(mock_get_vectorstore):
    mock_vectorstore = MagicMock()
    mock_get_vectorstore.return_value = mock_vectorstore
    chunks = [
        Document(page_content="First content", metadata={"source": "guide.pdf", "page": 1},),
        Document(page_content="Second content", metadata={"source": "guide.pdf", "page": 1},),
    ]
    index_documents(chunks)
    ids = mock_vectorstore.add_documents.call_args.kwargs["ids"]
    assert len(ids) == 2
    assert len(set(ids)) == 2