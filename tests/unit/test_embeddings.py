from unittest.mock import patch
from app.modules.rag.embeddings import get_embeddings
from app.core.config import settings

@patch("app.modules.rag.embeddings.HuggingFaceEmbeddings")
def test_get_embeddings(mock_embeddings):
    result = get_embeddings()
    mock_embeddings.assert_called_once_with(model_name=settings.EMBEDDING_MODEL, model_kwargs={"device": "cpu"}, encode_kwargs={"normalize_embeddings": True},)
    assert result == mock_embeddings.return_value