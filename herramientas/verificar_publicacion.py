"""Verifica los puntos de entrada y los materiales activos de la reserva de Chiclayo."""
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from urllib.parse import urlsplit, unquote
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / "demo_viru"))
from cuaderno import DEMO, TITULO, marco, html_autonomo


def check_links(text):
    for url in re.findall(r"https?://[^\s<>\x22\x60\[\]()]+",text):
        if url.startswith("https://codespaces.new/"):
            assert url == DEMO, url
        parsed = urlsplit(url)
        prefix = "/Arturo-GA/vigia-viru/"
        if parsed.hostname == "github.com" and parsed.path.startswith(prefix):
            route = unquote(parsed.path[len(prefix):])
            if route.startswith(("blob/main/", "tree/main/")):
                assert (ROOT / route.split("/",2)[2]).exists(), url


for relative in ("README.md","docs/Concepto_24.md","docs/Mensaje_equipo.md"):
    path = ROOT / relative
    body = path.read_text(encoding="utf-8")
    assert DEMO in body
    check_links(body)
    for local in re.findall(r"\]\(([^)]+)\)",body):
        if not urlsplit(local).scheme and not local.startswith("#"):
            assert (path.parent/local).exists(),local

dist = ROOT/"demo_viru/dist"
for name in ("index.html","multicorte.html","expediente.html"):
    assert "url=reserva.html" in (dist/name).read_text(encoding="utf-8")
page=(dist/"reserva.html").read_text(encoding="utf-8")
check_links(page)
for asset in re.findall(r'(?:src|href)="([^"#]+)"',page):
    if not urlsplit(asset).scheme: assert (dist/asset).exists(),asset
book=json.loads((ROOT/"Prevencion_Mercados.ipynb").read_text(encoding="utf-8"))
assert book["cells"][1]["outputs"][0]["data"]["text/html"] == [marco()]
assert "media/almacen.jpg" not in html_autonomo()
assert "/reserva.html" in (ROOT/".devcontainer/iniciar.sh").read_text()
for name in ("Defensa_Vigia","Guia_Vigia_Viru"):
    reader=PdfReader(ROOT/"docs"/(name+".pdf"))
    assert len(reader.pages)==3
    text=" ".join(p.extract_text() for p in reader.pages)
    assert all(term in text for term in ("Chiclayo","S/60","jabas"))
    urls=[obj.get_object().get("/A",{}).get("/URI","") for pg in reader.pages for obj in pg.get("/Annots",[])]
    assert DEMO in urls
    for u in urls: check_links(u)
with ZipFile(ROOT/"docs/Concepto_Viru_RIE01.docx") as doc:
    document="".join(ET.fromstring(doc.read("word/document.xml")).itertext())
    assert "condiciones precargadas" in document and DEMO in document
with ZipFile(ROOT/"docs/Reserva_Chiclayo.xlsx") as xlsx:
    assert "Reserva Chiclayo" in xlsx.read("xl/workbook.xml").decode()
print("Verificados los accesos, los archivos de la demo, el cuaderno, los dos PDF, el Word y la plantilla Excel.")
