from pathlib import Path
import pymupdf
from langchain_core.documents import Document
from app.modules.rag.cleaning import clean_text

DATA_DIRECTORY = Path("data/raw")

def load_pdf(file_path: Path) -> list[Document]:
    documents = []
    with pymupdf.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            raw_text = page.get_text("text")
            cleaned_text = clean_text(raw_text)
            if not cleaned_text:
                continue
            document = Document(page_content=cleaned_text,
                metadata={
                    "source": file_path.name,
                    "file_path": str(file_path),
                    "page": page_number,
                },
            )
            documents.append(document)
    return documents

def load_all_pdfs(directory: Path = DATA_DIRECTORY,) -> list[Document]:
    if not directory.exists():
        raise FileNotFoundError(f"PDF directory not found: {directory}")
    pdf_files = sorted(directory.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in: {directory}")
    all_documents = []
    for pdf_file in pdf_files:
        documents = load_pdf(pdf_file)
        all_documents.extend(documents)
        print(f"Loaded {pdf_file.name}: {len(documents)} pages")
    return all_documents
