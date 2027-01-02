from unittest.mock import MagicMock, patch
import pytest
from app.modules.rag.chain import answer_question, format_documents
from app.core.config import settings

def test_format_documents():
    document = MagicMock()
    document.page_content = "Irrigation water management."
    document.metadata = {
        "source": "irrigation.pdf",
        "page": 2,
    }
    result = format_documents([document])
    assert "Source: irrigation.pdf" in result
    assert "Page: 2" in result
    assert "Irrigation water management." in result

def test_format_documents_empty():
    result = format_documents([])
    assert result == ""

def test_answer_question_empty():
    with pytest.raises(ValueError, match="Question cannot be empty"):
        answer_question("")

def test_answer_question_no_documents():
    with patch("app.modules.rag.chain.search_documents", return_value=[],):
        result = answer_question("What is irrigation management?")
    assert result["answer"] == ("No relevant information was found in the documents.")
    assert result["sources"] == []

@patch("app.modules.rag.chain.get_llm")
@patch("app.modules.rag.chain.search_documents")
@patch("app.modules.rag.chain.RAG_PROMPT")
def test_answer_question_success(mock_prompt, mock_search, mock_get_llm,):
    document = MagicMock()
    document.page_content = "Measure irrigation water accurately."
    document.metadata = {
        "source": "irrigation.pdf",
        "page": 2,
    }
    mock_search.return_value = [document]
    mock_chain = MagicMock()
    mock_chain.invoke.return_value = "Measure water accurately."
    mock_prompt.__or__.return_value = mock_chain
    mock_chain.__or__.return_value = mock_chain
    mock_get_llm.return_value = MagicMock()
    result = answer_question("How can farmers manage irrigation water?")
    assert result["answer"] == "Measure water accurately."
    assert result["sources"] == [
        {
            "source": "irrigation.pdf",
            "page": 2,
        }
    ]
    mock_search.assert_called_once()
    mock_chain.invoke.assert_called_once()

@patch("app.modules.rag.chain.ChatGroq")
def test_get_llm(mock_chat_groq):
    from app.modules.rag.chain import get_llm
    result = get_llm()
    mock_chat_groq.assert_called_once_with(model=settings.GROQ_MODEL, api_key=settings.GROQ_API_KEY, temperature=0,)
    assert result == mock_chat_groq.return_value