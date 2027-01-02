from pathlib import Path
from unittest.mock import MagicMock, patch
import pytest
from app.modules.rag.ingestion import load_pdf, load_all_pdfs
from langchain_core.documents import Document

@patch("app.modules.rag.ingestion.pymupdf.open")
def test_load_pdf_success(mock_open):
    page = MagicMock()
    page.get_text.return_value = "Irrigation water management."
    pdf = MagicMock()
    pdf.__enter__.return_value = pdf
    pdf.__iter__.return_value = [page]
    mock_open.return_value = pdf
    result = load_pdf(Path("irrigation.pdf"))
    assert len(result) == 1
    assert isinstance(result[0], Document)
    assert result[0].page_content == "Irrigation water management."
    assert result[0].metadata == {
        "source": "irrigation.pdf",
        "file_path": "irrigation.pdf",
        "page": 1,
    }

@patch("app.modules.rag.ingestion.pymupdf.open")
def test_load_pdf_ignores_empty_pages(mock_open):
    page1 = MagicMock()
    page1.get_text.return_value = ""
    page2 = MagicMock()
    page2.get_text.return_value = "Water management."
    pdf = MagicMock()
    pdf.__enter__.return_value = pdf
    pdf.__iter__.return_value = [page1, page2]
    mock_open.return_value = pdf
    result = load_pdf(Path("guide.pdf"))
    assert len(result) == 1
    assert result[0].page_content == "Water management."
    assert result[0].metadata["page"] == 2

@patch("app.modules.rag.ingestion.load_pdf")
@patch("app.modules.rag.ingestion.Path.glob")
def test_load_all_pdfs_success(mock_glob, mock_load_pdf, tmp_path):
    pdf1 = tmp_path / "a.pdf"
    pdf2 = tmp_path / "b.pdf"
    mock_glob.return_value = [pdf2, pdf1]
    doc1 = Document(page_content="Document A")
    doc2 = Document(page_content="Document B")
    mock_load_pdf.side_effect = [[doc1], [doc2]]
    result = load_all_pdfs(tmp_path)
    assert len(result) == 2
    assert result == [doc1, doc2]
    assert mock_load_pdf.call_args_list[0].args[0] == pdf1
    assert mock_load_pdf.call_args_list[1].args[0] == pdf2

def test_load_all_pdfs_directory_not_found(tmp_path):
    missing_directory = tmp_path / "missing"
    with pytest.raises(FileNotFoundError, match="PDF directory not found"):
        load_all_pdfs(missing_directory)

@patch("app.modules.rag.ingestion.Path.glob")
def test_load_all_pdfs_no_pdf_files(mock_glob, tmp_path):
    mock_glob.return_value = []
    with pytest.raises(FileNotFoundError, match="No PDF files found"):
        load_all_pdfs(tmp_path)