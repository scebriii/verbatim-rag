"""
Configuración de tests. Parchea chromadb y openai ANTES de importar scripts.main,
porque ambos se inicializan al importar el módulo.
"""
import os
import sys

# Clave falsa para que OpenAI() no falle al instanciarse
os.environ.setdefault("OPENAI_API_KEY", "sk-test-fake-key-for-testing")

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from unittest.mock import MagicMock, patch
import pytest
from fastapi.testclient import TestClient

# ── Mock collection ──
mock_collection = MagicMock()
mock_collection.count.return_value = 0
mock_collection.get.return_value = {"ids": [], "metadatas": []}
mock_collection.query.return_value = {
    "documents": [["El contrato vence el 31 de diciembre de 2025."]],
    "metadatas": [[{"source": "contrato.pdf", "chunk_index": 0}]],
    "distances": [[0.12]],
}

# ── Parchear chromadb antes de importar scripts.main ──
_mock_chroma_client = MagicMock()
_mock_chroma_client.get_or_create_collection.return_value = mock_collection

_patcher = patch("chromadb.PersistentClient", return_value=_mock_chroma_client)
_patcher.start()

from scripts.main import app, get_collection  # noqa: E402

# Override de dependency injection: get_collection() devuelve nuestro mock
app.dependency_overrides[get_collection] = lambda: mock_collection


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_collection():
    """Reinicia el mock entre tests para evitar contaminación."""
    mock_collection.reset_mock()
    mock_collection.count.return_value = 0
    mock_collection.get.return_value = {"ids": [], "metadatas": []}
    mock_collection.query.return_value = {
        "documents": [["El contrato vence el 31 de diciembre de 2025."]],
        "metadatas": [[{"source": "contrato.pdf", "chunk_index": 0}]],
        "distances": [[0.12]],
    }
    yield
