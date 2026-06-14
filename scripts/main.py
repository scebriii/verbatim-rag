import sys
import os

# Permite importar src/ cuando se ejecuta desde scripts/ o desde la raíz
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv()  # debe ejecutarse ANTES de importar src/embeddings.py, que lee OPENAI_API_KEY

from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import chromadb

from src.pdf_parser import extract_text_from_pdf
from src.chunker import chunk_text
from src.embeddings import store_chunks, search_similar, generate_answer

app = FastAPI(title="RAG-AI", description="Sistema de preguntas sobre documentos PDF")

_chroma_client = chromadb.PersistentClient(path="./chroma_db")
_collection = _chroma_client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"},  # similitud coseno, ideal para embeddings de texto
)


def get_collection():
    """Dependency injection — permite reemplazar la colección en tests."""
    return _collection


app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/")
def root():
    return FileResponse("frontend/index.html")


@app.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...),
    collection=Depends(get_collection),
):
    """
    Recibe un PDF, extrae texto, lo divide en chunks,
    genera embeddings y los guarda en ChromaDB.
    """
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Solo se aceptan archivos PDF")

    content = await file.read()
    text = extract_text_from_pdf(content)

    if not text.strip():
        raise HTTPException(status_code=422, detail="No se pudo extraer texto del PDF")

    chunks = chunk_text(text)
    store_chunks(chunks, file.filename, collection)

    return {
        "document": file.filename,
        "chunks": len(chunks),
        "characters": len(text),
    }


class QueryRequest(BaseModel):
    question: str
    n_results: int = 3


@app.post("/query")
def query_documents(
    request: QueryRequest,
    collection=Depends(get_collection),
):
    """
    Recibe una pregunta, busca los chunks más relevantes en ChromaDB
    y genera respuesta con GPT-4o-mini usando ese contexto.
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="La pregunta no puede estar vacía")

    if collection.count() == 0:
        raise HTTPException(status_code=404, detail="No hay documentos cargados")

    relevant_chunks = search_similar(request.question, collection, request.n_results)
    answer = generate_answer(request.question, relevant_chunks)

    return {
        "answer": answer,
        "sources": [
            {
                "source": c["source"],
                "chunk_index": c["chunk_index"],
                "distance": round(c["distance"], 4),
            }
            for c in relevant_chunks
        ],
    }


@app.get("/documents")
def list_documents(collection=Depends(get_collection)):
    """Lista todos los documentos cargados (nombres únicos)."""
    if collection.count() == 0:
        return {"documents": []}

    result = collection.get(include=["metadatas"])
    sources = sorted({m["source"] for m in result["metadatas"]})
    return {"documents": sources}


@app.delete("/documents/{document_name}")
def delete_document(document_name: str, collection=Depends(get_collection)):
    """Elimina todos los chunks de un documento de ChromaDB."""
    existing = collection.get(where={"source": document_name})
    if not existing["ids"]:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    collection.delete(ids=existing["ids"])
    return {"deleted": document_name, "chunks_removed": len(existing["ids"])}
