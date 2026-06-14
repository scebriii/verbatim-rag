import fitz  # pymupdf
from src.pdf_parser import extract_text_from_pdf


def _make_pdf(text: str) -> bytes:
    """Crea un PDF en memoria con el texto dado."""
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), text)
    return doc.tobytes()


def _make_multipage_pdf(pages: list[str]) -> bytes:
    doc = fitz.open()
    for text in pages:
        page = doc.new_page()
        page.insert_text((72, 72), text)
    return doc.tobytes()


def test_extrae_texto_simple():
    pdf = _make_pdf("Hola mundo desde un PDF de prueba")
    text = extract_text_from_pdf(pdf)
    assert "Hola mundo" in text


def test_extrae_texto_multipagina():
    pdf = _make_multipage_pdf(["Página uno", "Página dos", "Página tres"])
    text = extract_text_from_pdf(pdf)
    assert "Página uno" in text
    assert "Página dos" in text
    assert "Página tres" in text


def test_pdf_vacio_devuelve_string_vacio():
    doc = fitz.open()
    doc.new_page()  # página en blanco
    text = extract_text_from_pdf(doc.tobytes())
    assert text.strip() == ""


def test_paginas_separadas_por_doble_salto():
    pdf = _make_multipage_pdf(["Primera", "Segunda"])
    text = extract_text_from_pdf(pdf)
    assert "\n\n" in text


def test_devuelve_string():
    pdf = _make_pdf("Test")
    result = extract_text_from_pdf(pdf)
    assert isinstance(result, str)
