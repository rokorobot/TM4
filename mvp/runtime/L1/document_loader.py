"""
Document Loader Component (L1).
Extracts text from various file formats for ingestion into the Knowledge Base.
Supported formats: .pdf, .docx, .html, .txt, .md
"""
import os
import logging
from typing import Optional

# Optional dependencies
try:
    import pypdf
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    import docx
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    from bs4 import BeautifulSoup
    BS4_AVAILABLE = True
except ImportError:
    BS4_AVAILABLE = False

class DocumentLoader:
    def load_file(self, file_path: str) -> str:
        """
        Loads a file and extracts its text content.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
            
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == ".pdf":
            return self._load_pdf(file_path)
        elif ext == ".docx":
            return self._load_docx(file_path)
        elif ext in [".html", ".htm"]:
            return self._load_html(file_path)
        elif ext in [".txt", ".md", ".json", ".py", ".js", ".css"]:
            return self._load_text(file_path)
        else:
            raise ValueError(f"Unsupported file extension: {ext}")

    def _load_pdf(self, path: str) -> str:
        if not PDF_AVAILABLE:
            raise ImportError("pypdf is required for PDF support.")
        
        text = []
        try:
            reader = pypdf.PdfReader(path)
            for page in reader.pages:
                text.append(page.extract_text())
            return "\n".join(text)
        except Exception as e:
            raise RuntimeError(f"Failed to parse PDF: {e}")

    def _load_docx(self, path: str) -> str:
        if not DOCX_AVAILABLE:
            raise ImportError("python-docx is required for DOCX support.")
            
        try:
            doc = docx.Document(path)
            return "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            raise RuntimeError(f"Failed to parse DOCX: {e}")

    def _load_html(self, path: str) -> str:
        if not BS4_AVAILABLE:
            raise ImportError("beautifulsoup4 is required for HTML support.")
            
        try:
            with open(path, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f, "html.parser")
                return soup.get_text(separator="\n")
        except Exception as e:
            raise RuntimeError(f"Failed to parse HTML: {e}")

    def _load_text(self, path: str) -> str:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except UnicodeDecodeError:
            # Fallback to latin-1 if utf-8 fails
            with open(path, "r", encoding="latin-1") as f:
                return f.read()
