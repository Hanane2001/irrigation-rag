from unittest.mock import MagicMock, patch
import pytest
from app.modules.rag.retriever import get_retriever, search_documents
from app.core.config import settings

@patch("app.modules.rag.retriever.get_vectorstore")
def test_get_retriever(mock_get_vectorstore):
    mock_vectorstore = MagicMock()
    mock_retriever = MagicMock()
    mock_vectorstore.as_retriever.return_value = mock_retriever
    mock_get_vectorstore.return_value = mock_vectorstore
    result = get_retriever()
    mock_get_vectorstore.assert_called_once()
    mock_vectorstore.as_retriever.assert_called_once_with(search_type="similarity", search_kwargs={"k": settings.RETRIEVER_TOP_K},)
    assert result == mock_retriever

def test_search_documents_empty_question():
    with pytest.raises(ValueError, match="Question cannot be empty"):
        search_documents("")

def test_search_documents_whitespace_question():
    with pytest.raises(ValueError, match="Question cannot be empty"):
        search_documents("   ")

@patch("app.modules.rag.retriever.get_retriever")
def test_search_documents_success(mock_get_retriever):
    mock_retriever = MagicMock()
    expected_documents = [
        MagicMock(),
        MagicMock(),
        MagicMock(),
    ]
    mock_retriever.invoke.return_value = expected_documents
    mock_get_retriever.return_value = mock_retriever
    result = search_documents("How can farmers manage irrigation water?")
    mock_get_retriever.assert_called_once()
    mock_retriever.invoke.assert_called_once_with("How can farmers manage irrigation water?")
    assert result == expected_documents