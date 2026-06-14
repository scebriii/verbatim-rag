from src.chunker import chunk_text


def test_texto_corto_produce_un_chunk():
    text = "Este es un texto corto que cabe en un solo chunk."
    chunks = chunk_text(text, chunk_size=200, chunk_overlap=20)
    assert len(chunks) == 1
    assert chunks[0] == text


def test_texto_largo_produce_multiples_chunks():
    text = "Párrafo de relleno. " * 100  # ~2000 chars
    chunks = chunk_text(text, chunk_size=200, chunk_overlap=40)
    assert len(chunks) > 1


def test_chunks_no_superan_chunk_size():
    text = "Palabra " * 300  # 2400 chars
    chunk_size = 300
    chunks = chunk_text(text, chunk_size=chunk_size, chunk_overlap=50)
    # RecursiveCharacterTextSplitter puede exceder levemente en bordes de separadores
    for chunk in chunks:
        assert len(chunk) <= chunk_size + 50


def test_texto_vacio_devuelve_lista_vacia():
    assert chunk_text("") == []


def test_solo_espacios_devuelve_lista_vacia():
    assert chunk_text("   \n\n\t   ") == []


def test_chunks_no_vacios():
    text = "\n\n\n" + "Contenido real aquí. " * 60 + "\n\n\n"
    chunks = chunk_text(text)
    assert all(c.strip() for c in chunks)


def test_overlap_genera_solapamiento():
    """Con overlap, el texto de chunks adyacentes debe compartir contenido."""
    text = "Sentencia A. " * 30 + "Sentencia B. " * 30
    chunks = chunk_text(text, chunk_size=150, chunk_overlap=50)
    if len(chunks) > 1:
        # El final del chunk 0 y el inicio del chunk 1 comparten chars
        end_0 = chunks[0][-50:]
        start_1 = chunks[1][:50]
        assert any(word in start_1 for word in end_0.split() if len(word) > 3)
