import fitz  # pymupdf


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extrae texto de un PDF dado como bytes. Devuelve string con páginas separadas por doble salto."""
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []
    for page in doc:
        text = page.get_text()
        if text.strip():
            pages.append(text)
    doc.close()
    return "\n\n".join(pages)
