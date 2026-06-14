from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 150,
) -> list[str]:
    """
    Divide texto en fragmentos solapados para RAG.

    Separadores por orden de prioridad:
      1. Párrafos (\n\n)  — corte más natural, preserva contexto
      2. Líneas (\n)
      3. Oraciones (". ")
      4. Palabras (" ")
      5. Caracteres ("")  — último recurso
    """
    if not text.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_text(text)
    return [c for c in chunks if c.strip()]
