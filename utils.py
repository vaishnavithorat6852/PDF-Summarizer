import os
import tempfile
from typing import List

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class PDFProcessingError(Exception):
    pass


def save_uploaded_file(uploaded_file, upload_dir: str = "uploads") -> str:
    os.makedirs(upload_dir, exist_ok=True)

    fd, temp_path = tempfile.mkstemp(suffix=".pdf", dir=upload_dir)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(uploaded_file.getbuffer())
    except Exception as exc:
        raise PDFProcessingError(f"Could not save uploaded file: {exc}") from exc

    return temp_path


def load_pdf_documents(file_path: str) -> List[Document]:
    if not os.path.exists(file_path):
        raise PDFProcessingError("Uploaded file could not be found on disk.")

    try:
        loader = PyPDFLoader(file_path)
        documents = loader.load()
    except Exception as exc:
        raise PDFProcessingError(
            f"Failed to parse PDF. The file may be corrupted or password "
            f"protected. Details: {exc}"
        ) from exc

    if not documents:
        raise PDFProcessingError("No readable text was found in this PDF.")

    return documents


def split_documents(
    documents: List[Document],
    chunk_size: int = 2000,
    chunk_overlap: int = 200,
) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(documents)

    if not chunks:
        raise PDFProcessingError("Document could not be split into chunks.")

    return chunks


def count_words(documents: List[Document]) -> int:
    return sum(len(doc.page_content.split()) for doc in documents)


def cleanup_file(file_path: str) -> None:
    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
    except OSError:
        pass
