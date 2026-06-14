import os
from openai import OpenAI

_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# text-embedding-3-small: 1536 dimensiones, barato (~$0.02/M tokens)
_EMBED_MODEL = "text-embedding-3-small"
_CHAT_MODEL = "gpt-4o-mini"


def get_embedding(text: str) -> list[float]:
    """Convierte texto en vector de 1536 floats usando OpenAI."""
    response = _client.embeddings.create(
        model=_EMBED_MODEL,
        input=text.replace("\n", " "),
    )
    return response.data[0].embedding


def store_chunks(chunks: list[str], document_name: str, collection) -> None:
    """
    Guarda chunks en ChromaDB con sus embeddings.
    Si el documento ya existe, elimina los chunks anteriores primero.
    """
    existing = collection.get(where={"source": document_name})
    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    embeddings = [get_embedding(chunk) for chunk in chunks]
    ids = [f"{document_name}__chunk_{i}" for i in range(len(chunks))]
    metadatas = [
        {"source": document_name, "chunk_index": i}
        for i in range(len(chunks))
    ]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids,
        metadatas=metadatas,
    )


def search_similar(query: str, collection, n_results: int = 3) -> list[dict]:
    """
    Busca los n chunks más cercanos semánticamente a la query.
    Distancia coseno: 0 = idéntico, 2 = opuesto.
    """
    total = collection.count()
    n = min(n_results, total)
    if n == 0:
        return []

    query_embedding = get_embedding(query)
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n,
        include=["documents", "metadatas", "distances"],
    )

    return [
        {
            "text": doc,
            "source": meta["source"],
            "chunk_index": meta["chunk_index"],
            "distance": dist,
        }
        for doc, meta, dist in zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        )
    ]


def generate_answer(question: str, context_chunks: list[dict]) -> str:
    """Genera respuesta usando GPT-4o-mini con los chunks recuperados como contexto."""
    context = "\n\n---\n\n".join(c["text"] for c in context_chunks)

    response = _client.chat.completions.create(
        model=_CHAT_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Eres un asistente experto en analizar documentos. "
                    "Responde usando SOLO la información del contexto proporcionado. "
                    "Si la respuesta no está en el contexto, di exactamente: "
                    "'No encuentro esa información en los documentos cargados.' "
                    "Sé conciso y preciso."
                ),
            },
            {
                "role": "user",
                "content": f"Contexto del documento:\n{context}\n\nPregunta: {question}",
            },
        ],
        temperature=0.1,
    )
    return response.choices[0].message.content
