"""Coteja el texto de los dos PDF originales con los ocho tramos de la demo.

Requiere Python con pypdf y Node. Ejemplo desde la raíz del repositorio:
python herramientas/verificar_partes_multicorte.py --directorio ../tmp --descargar
En ejecuciones posteriores se puede omitir --descargar para trabajar sin red.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.request import urlopen

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
DOCS = {
    "2017": ("COEN-115.pdf", 3, "8b5eb74542bfe17dc04ea2fe1919f6398a5fb9d4686f3fca57dc14d134362ff0",
             "115/ 07-abril-2017 / hora: 10:00 am", "07/04/2017 · 10:00"),
    "2023": ("COEN-1328.pdf", 21, "b79409b28fe28f59c3d28a2dba1c6c82f44bacf1ec99b2d51ff9f230f38fa51b",
             "1328 - 23/4/2023 / coen - indeci / 06:50 horas", "23/04/2023 · 06:50"),
}

# Código, lugar y progresivas identifican la fila; los desvíos deben constar en la misma fila.
CHECKS = {
    "2017": [
        ("PE-1NT", "Paimas – Puente Paraje", "kilometro 26", "via alterna"),
        ("PE-1NK", "Catacaos – La Unión", "kilometro 128", "pedregal chico"),
        ("PE-04", "Óvalo Bayóvar – Bappo", "kilometros 5 y 19", ""),
        ("PE-1NN", "Sullana – El Alamor", "kilometro 52", ""),
    ],
    "2023": [
        ("PE-1NR", "Tambogrande – Chulucanas", "km 12+900", "quebrada san francisco"),
        ("PE-02C", "Sector Morropón", "km 4+832-km 7+197", ""),
        ("PE-04", "El Cruce – desvío Sechura", "km 6+000-km 6+100", "catacaos-la union-sechura"),
        ("PE-02A", "Desvío Palambla – Cruz Blanca", "km 93+000", "los ranchos"),
    ],
}


def normalized(text):
    text = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c))
    text = re.sub(r"\s+", " ", text.translate(str.maketrans("–—", "--")))
    return re.sub(r"\s*-\s*", "-", text).replace("k ilometro", "kilometro").strip()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(episode, directory, download):
    year = episode["id"]
    name, page, digest, header, issue = DOCS[year]
    path = directory / name
    url = episode["source"]["url"]
    require(url.endswith(f"#page={page}") and episode["issue"] == issue, "Revisar página y edición en la demo.")
    if not path.is_file() and download:
        directory.mkdir(parents=True, exist_ok=True)
        with urlopen(url.split("#")[0], timeout=60) as response:
            body = response.read()
        require(hashlib.sha256(body).hexdigest() == digest, f"{name}: el PDF publicado cambió.")
        path.write_bytes(body)
    require(path.is_file(), f"Falta {path}; utiliza --descargar o guarda la copia oficial con ese nombre.")
    require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"El archivo {name} no es la edición verificada.")
    reader = PdfReader(path)
    require(normalized(header) in normalized(reader.pages[0].extract_text()), f"{name}: edición incorrecta.")
    page_text = normalized(reader.pages[page - 1].extract_text())
    if year == "2017":
        require("carreteras que aun continuan interrumpidas" in page_text, "Falta el encabezado del listado.")
        rows = page_text.split("departamento de piura provincias de")[1:]
    else:
        require("actualizado al 23 de abril de 2023, a las 00:05 horas" in page_text and "00:05" in episode["snapshot"],
                "Las horas de emisión y de actualización deben distinguirse.")
        rows = page_text.split("red vial nacional: ")[1:]
    require(len(episode["roads"]) == len(CHECKS[year]), "Cantidad de tramos inesperada.")
    for road, (code, place, km, detail) in zip(episode["roads"], CHECKS[year]):
        require((road["code"], road["place"]) == (code, place), f"Ficha de demo distinta: {code}, {place}")
        if year == "2017":
            items = (code.lower().replace("-", " "), normalized(place), km, "transito se encuentra interrumpido", detail)
            matches = [row for row in rows if all(item in row for item in items)]
        else:
            # La columna ESTADO va inmediatamente después del bloque AFECTACIÓN, antes del relato de los trabajos.
            matches = [row for row in rows if row.startswith(code.lower() + ",")
                       and re.search(re.escape(km) + r"\s+transito interrumpido\b", row) and detail in row]
        require(len(matches) == 1, f"No se pudo aislar exactamente una fila interrumpida para {code} {km}.")
        print(f"  {road['id']} | {code} | {place} | {km} | interrumpido")
    print(f"  {name} | p. {page} | sha256 {digest}\n  {url}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directorio", type=Path, required=True)
    parser.add_argument("--descargar", action="store_true", help="Descarga los originales ausentes.")
    args = parser.parse_args()
    app = subprocess.check_output(
        ["node", "-e", "console.log(JSON.stringify(require('./demo_viru/dist/multicorte-datos.js').episodes))"],
        cwd=ROOT, encoding="utf-8")
    for episode in json.loads(app):
        verify(episode, args.directorio, args.descargar)
