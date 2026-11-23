"""Revisa los enlaces que recibe el equipo. Ejecutar con Python y pypdf."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
REPO = "Arturo-GA/vigia-viru"
DEMO = f"https://codespaces.new/{REPO}/tree/comite-preventivo?quickstart=1"
FORM = "docs/Concepto_24.md"
GUIDE = "docs/Guia_Vigia_Viru.pdf"
DEFENSA = "docs/Defensa_Vigia.pdf"
WORD = "docs/Concepto_Viru_RIE01.docx"
SHEET = "docs/Viru_piloto_48h.xlsx"
COMPARACION = "docs/Comparacion_Chiclayo.xlsx"


def office_links(path):
    with ZipFile(path) as archive:
        return [rel.get("Target") for name in archive.namelist() if name.endswith(".rels")
                for rel in ET.fromstring(archive.read(name)) if rel.get("Type", "").endswith("/hyperlink")]


def check_url(url):
    parsed = urlsplit(url)
    if parsed.hostname == "codespaces.new":
        assert url == DEMO, f"Entrada no canónica: {url}"
    if parsed.hostname and parsed.hostname.endswith((".github.dev", ".app.github.dev")):
        raise ValueError("Un enlace personal no sirve para compartir la demo")
    prefix = "/" + REPO + "/"
    if parsed.hostname == "github.com" and parsed.path.startswith(prefix):
        route = unquote(parsed.path[len(prefix):])
        if route != "invitations":
            assert route.startswith("blob/main/"), url
            assert (ROOT / route.removeprefix("blob/main/")).is_file(), url


def main():
    for doc in ROOT.rglob("*.md"):
        body = doc.read_text(encoding="utf-8-sig")
        links = re.findall(r"https?://[^\s<>\x22\x60\[\]()]+", body)
        for link in links:
            check_url(link)
        for rel in re.findall(r"\]\(([^)]+)\)", body):
            if not urlsplit(rel).scheme and not rel.startswith("#"):
                assert (doc.parent / unquote(rel.split("#")[0])).is_file(), (doc, rel)
        if doc in (ROOT / "README.md", ROOT / FORM):
            assert DEMO in links
    guide = PdfReader(ROOT / GUIDE)
    pdf_links = [annotation.get_object().get("/A", {}).get("/URI")
                 for page in guide.pages for annotation in page.get("/Annots", [])]
    pdf_links = [url for url in pdf_links if url]
    word_links = office_links(ROOT / WORD)
    for doc_links in (pdf_links, word_links):
        assert DEMO in doc_links
    for url in pdf_links + word_links + office_links(ROOT / SHEET) + office_links(ROOT / COMPARACION):
        check_url(url)
    assert any(DEMO in page.extract_text() for page in guide.pages)
    config = json.loads((ROOT / ".devcontainer/devcontainer.json").read_text(encoding="utf-8"))
    notebook, = config["customizations"]["codespaces"]["openFiles"]
    app_dir = ROOT / "demo_viru"
    sys.path.insert(0, str(app_dir))
    from cuaderno import html_autonomo, marco
    book = json.loads((ROOT / notebook).read_text(encoding="utf-8"))
    assert book["cells"][1]["outputs"][0]["data"]["text/html"] == [marco()]
    # El HTML portátil se genera localmente y puede faltar en una copia recién clonada.
    portable = ROOT / "Demo_Viru.html"
    if portable.exists():
        assert portable.read_text(encoding="utf-8") == html_autonomo()
    for nombre in ("index.html", "expediente.html"):
        entrada = (app_dir / "dist" / nombre).read_text(encoding="utf-8")
        assert 'url=multicorte.html' in entrada and 'href="multicorte.html"' in entrada, nombre
    assert (ROOT / DEFENSA).is_file() and len(PdfReader(ROOT / DEFENSA).pages) > 0
    assert DEFENSA in (ROOT / "README.md").read_text(encoding="utf-8")
    assert "lector-partes.js" in (app_dir / "dist/un-corte.html").read_text(encoding="utf-8")
    mesa = (app_dir / "dist/multicorte.html").read_text(encoding="utf-8")
    assert 'id="prevencion"' in mesa and 'id="prueba"' in mesa
    assert not re.search(r'<script\s[^>]*src=|<link[^>]*rel="stylesheet"', html_autonomo())
    print("Entrada actual, cuaderno, enlaces privados y PDF de defensa verificados. "
          f"Guía financiera de {len(guide.pages)} páginas y anexos históricos disponibles.")


if __name__ == "__main__":
    main()
