# Verbatim — Pregunta a tus documentos PDF

Sistema RAG (Retrieval-Augmented Generation) que permite subir cualquier PDF y hacerle preguntas en lenguaje natural. El sistema extrae el texto, lo divide en fragmentos, genera embeddings semánticos y usa GPT-4o mini para responder con contexto real del documento.

![Demo de Verbatim](demo.gif)

## Cómo funciona

```
UPLOAD
PDF → extracción de texto (pymupdf)
    → chunking con overlap (langchain)
    → embeddings (text-embedding-3-small)
    → almacenamiento en ChromaDB

QUERY
Pregunta → embedding
         → búsqueda semántica en ChromaDB (cosine similarity, top-3)
         → GPT-4o mini genera respuesta con ese contexto
```

## Stack

| Capa | Tecnología |
|------|-----------|
| Backend | FastAPI + Uvicorn |
| Vector store | ChromaDB (persistente, cosine similarity) |
| Embeddings | OpenAI `text-embedding-3-small` |
| Generación | OpenAI `gpt-4o-mini` |
| Extracción PDF | PyMuPDF |
| Chunking | LangChain Text Splitters |
| Frontend | HTML + CSS + JS (sin frameworks) |
| Tests | pytest + httpx |

## Estructura

```
├── scripts/
│   └── main.py          # FastAPI app + endpoints
├── src/
│   ├── pdf_parser.py    # Extracción de texto con pymupdf
│   ├── chunker.py       # División en chunks con overlap
│   └── embeddings.py    # Embeddings, búsqueda y generación
├── frontend/
│   └── index.html       # UI completa (drag & drop, Q&A, bulk delete)
├── tests/               # 23 tests (pytest)
├── .env.example
└── requirements.txt
```

## API

| Método | Ruta | Descripción |
|--------|------|-------------|
| `POST` | `/upload` | Sube y procesa un PDF (soporta múltiples archivos) |
| `POST` | `/query` | Pregunta sobre los documentos cargados |
| `GET` | `/documents` | Lista documentos en ChromaDB |
| `DELETE` | `/documents/{name}` | Elimina un documento |

## Quick Start

```bash
# 1. Clonar e instalar dependencias
git clone https://github.com/scebriii/verbatim-rag.git
cd verbatim-rag
pip install -r requirements.txt

# 2. Configurar API key de OpenAI
cp .env.example .env
# Editar .env y añadir OPENAI_API_KEY=sk-...

# 3. Arrancar servidor (desde la raíz)
uvicorn scripts.main:app --reload

# 4. Abrir en el navegador
# http://localhost:8000
```

En Windows también puedes usar `start.bat` para arrancar y abrir el navegador automáticamente.

## Tests

```bash
pytest tests/ -v
# 23 tests · 0 fallos
```

## Parámetros de chunking

```python
chunk_size    = 800   # caracteres por chunk
chunk_overlap = 150   # solapamiento entre chunks adyacentes
```

Ajustables en `src/chunker.py` según el tipo de documento.

## Requisitos

- Python 3.10+
- API key de OpenAI (modelos `text-embedding-3-small` y `gpt-4o-mini`)
