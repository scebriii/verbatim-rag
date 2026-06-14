"""Tests de endpoints. El client fixture viene de conftest.py (chromadb + openai mockeados)."""
from unittest.mock import patch, MagicMock
from tests.conftest import mock_collection


def test_root_sirve_html(client):
    res = client.get("/")
    assert res.status_code == 200
    assert "text/html" in res.headers["content-type"]


def test_upload_rechaza_no_pdf(client):
    res = client.post(
        "/upload",
        files={"file": ("notas.txt", b"texto plano", "text/plain")},
    )
    assert res.status_code == 400
    assert "PDF" in res.json()["detail"]


def test_upload_pdf_exitoso(client):
    import fitz
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Contrato de arrendamiento firmado el 1 enero 2025.")
    pdf_bytes = doc.tobytes()

    # Parchear en scripts.main donde fue importado (no en src.embeddings)
    with patch("scripts.main.store_chunks") as mock_store:
        res = client.post(
            "/upload",
            files={"file": ("contrato.pdf", pdf_bytes, "application/pdf")},
        )
    assert res.status_code == 200
    data = res.json()
    assert data["document"] == "contrato.pdf"
    assert data["chunks"] >= 1
    assert data["characters"] > 0


def test_upload_pdf_sin_texto(client):
    import fitz
    doc = fitz.open()
    doc.new_page()  # página en blanco
    pdf_bytes = doc.tobytes()

    res = client.post(
        "/upload",
        files={"file": ("vacio.pdf", pdf_bytes, "application/pdf")},
    )
    assert res.status_code == 422


def test_query_pregunta_vacia(client):
    res = client.post("/query", json={"question": ""})
    assert res.status_code == 400


def test_query_sin_documentos(client):
    mock_collection.count.return_value = 0
    res = client.post("/query", json={"question": "¿Qué dice el documento?"})
    assert res.status_code == 404


def test_query_con_documentos(client):
    mock_collection.count.return_value = 5

    with patch("scripts.main.search_similar") as mock_search, \
         patch("scripts.main.generate_answer") as mock_gen:

        mock_search.return_value = [
            {"text": "El contrato vence el 31/12/2025.", "source": "contrato.pdf", "chunk_index": 0, "distance": 0.12}
        ]
        mock_gen.return_value = "El contrato vence el 31 de diciembre de 2025."

        res = client.post("/query", json={"question": "¿Cuándo vence el contrato?"})

    assert res.status_code == 200
    data = res.json()
    assert "answer" in data
    assert len(data["sources"]) == 1
    assert data["sources"][0]["source"] == "contrato.pdf"


def test_list_documents_vacio(client):
    mock_collection.count.return_value = 0
    res = client.get("/documents")
    assert res.status_code == 200
    assert res.json() == {"documents": []}


def test_list_documents_con_docs(client):
    mock_collection.count.return_value = 3
    mock_collection.get.return_value = {
        "ids": ["doc1__chunk_0", "doc1__chunk_1", "doc2__chunk_0"],
        "metadatas": [
            {"source": "contrato.pdf", "chunk_index": 0},
            {"source": "contrato.pdf", "chunk_index": 1},
            {"source": "factura.pdf", "chunk_index": 0},
        ],
    }
    res = client.get("/documents")
    assert res.status_code == 200
    docs = res.json()["documents"]
    assert "contrato.pdf" in docs
    assert "factura.pdf" in docs
    assert docs == sorted(docs)  # orden alfabético


def test_delete_document_existente(client):
    mock_collection.get.return_value = {
        "ids": ["contrato.pdf__chunk_0", "contrato.pdf__chunk_1"],
        "metadatas": [],
    }
    res = client.delete("/documents/contrato.pdf")
    assert res.status_code == 200
    assert res.json()["chunks_removed"] == 2
    mock_collection.delete.assert_called_once()


def test_delete_document_no_existe(client):
    mock_collection.get.return_value = {"ids": [], "metadatas": []}
    res = client.delete("/documents/inexistente.pdf")
    assert res.status_code == 404
