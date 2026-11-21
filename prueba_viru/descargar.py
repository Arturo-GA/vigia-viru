"""Descarga las fuentes públicas. Ejecutar con Python, requests y pypdf."""
import csv
import hashlib
import json
import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "datos"
RAW = DATA / "originales"
INDICE = []
FINALIDAD = {
    "aviso_036.html": "Aviso emitido el 14/03/2017, fuente operativa al corte.",
    "informe_puente.pdf": "Evidencia posterior independiente del colapso del 18/03. No se usa para ordenar llamadas.",
    "transito_inei.pdf": "Evidencia agregada posterior: tráfico de vehículos pesados en la garita de Virú en marzo de 2017, frente a marzo de 2016. No es una etiqueta de pérdida de clientes.",
    "estacion_senamhi.pdf": "Boletín regional de marzo de 2017, tabla 2. Observación terrestre de la estación Trujillo para contrastar la señal meteorológica regional.",
    "directorio_inei.pdf": "Directorio Nacional de Mercados de Abastos, CENAMA 2016. Nombres y direcciones, no relaciones comerciales.",
}


def download(filename, url, params=None):
    res = requests.get(url, params=params, timeout=(15, 90))
    res.raise_for_status()
    blob = res.content
    if filename.endswith(".pdf"):
        assert blob.startswith(b"%PDF"), filename
    elif filename.endswith((".json", ".geojson")):
        parsed = res.json()
        assert "error" not in parsed, str(parsed)[:250]
    if filename.startswith("aviso"):
        assert "LLUVIAS EN EL NORTE" in res.text.upper()
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / filename).write_bytes(blob)
    INDICE.append({"archivo": filename, "url": res.url, "bytes": len(blob),
                   "sha256": hashlib.sha256(blob).hexdigest(),
                   "uso": FINALIDAD.get(filename, "")})
    return blob


def save_csv(file, rows):
    with file.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def weather():
    rows = []
    for name, lon, lat in [("puente_Viru", -78.783073, -8.422643),
                           ("interior_cuenca_referencia", -78.55, -8.23)]:
        fname = "power_" + name + ".json"
        FINALIDAD[fname] = "Precipitación diaria corregida de NASA POWER, serie retrospectiva. No mide directamente el tablero del puente."
        data = json.loads(download(fname, "https://power.larc.nasa.gov/api/temporal/daily/point",
                  {"parameters": "PRECTOTCORR", "community": "AG", "longitude": lon, "latitude": lat,
                   "start": "20170301", "end": "20170321", "format": "JSON"}))
        series = data["properties"]["parameter"]["PRECTOTCORR"]
        assert len(series) == 21 and all(x >= 0 for x in series.values())
        for day, value in sorted(series.items()):
            rows.append({"punto_solicitado": name, "lon": lon, "lat": lat,
                         "fecha": day[:4] + "-" + day[4:6] + "-" + day[6:],
                         "precipitacion_mm_dia": value, "producto": "NASA POWER PRECTOTCORR"})
    save_csv(DATA / "lluvia_marzo_2017.csv", rows)


def documents():
    docs = [
        ("aviso_036.html","https://www.senamhi.gob.pe/?a=2017&b=036&c=022&d=SENA&p=avisos-detalle-historico"),
        ("directorio_inei.pdf","https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf"),
        ("informe_puente.pdf","https://www.defensoria.gob.pe/wp-content/uploads/2018/11/Informe-Defensorial-N%C2%B0-178-La-gesti%C3%B3n-de-riesgos-en-las-concesiones-viales-Lecciones-del-fen%C3%B3meno-El-Ni%C3%B1o-Costero.pdf"),
        ("transito_inei.pdf","https://www.inei.gob.pe/media/MenuRecursivo/noticias/nota-de-prensa-n103-2017-inei_1.pdf"),
        ("estacion_senamhi.pdf","https://www.senamhi.gob.pe/load/file/03701SENA-46.pdf"),
    ]
    with ThreadPoolExecutor(max_workers=3) as ex:
        list(ex.map(lambda v: download(*v), docs))


def geography():
    box = {"geometry": "-79.09,-8.59,-78.62,-8.04", "geometryType":"esriGeometryEnvelope",
           "inSR":4326, "outSR":4326, "spatialRel":"esriSpatialRelIntersects",
           "returnGeometry":"true", "f":"geojson"}
    roadfile = "panamericana_pe1n.geojson"
    FINALIDAD[roadfile] = "Provías Descentralizado, PE-1N que intersecta la ventana del corredor. Se conservan los tramos completos y el atributo de actualización, que puede ser posterior a 2017."
    reply = download(roadfile, "https://gis.proviasdes.gob.pe/server/rest/services/Mapa_Interv_GMS_3_MIL1/MapServer/5/query",
              {**box, "where":"cCodRuta='PE-1N'", "outFields":"OBJECTID_1,cCodRuta,NOMBDIST,NOMBPROV,FECHA_ACT,cSentido,Tramo",
               "geometryPrecision":6, "maxAllowableOffset":0.00015, "resultRecordCount":2000})
    fc=json.loads(reply)
    assert len(fc["features"]) >= 3 and not fc.get("exceededTransferLimit")
    fname = "puentes_viru.geojson"
    FINALIDAD[fname] = "Inventario MTC / IDEP. Recorte del valle. La consulta no certifica el estado ni el alineamiento exacto en marzo de 2017."
    reply=download(fname,"https://www.idep.gob.pe/geoportal/rest/services/INSTITUCIONALES/MTC/FeatureServer/7/query",
              {**box,"geometry":"-78.86,-8.55,-78.63,-8.30","outFields":"OBJECTID,NombrePuen,CodigoPuen,KmInicio,LongitudMt"})
    assert any(f["properties"]["NombrePuen"]=="VIRU" for f in json.loads(reply)["features"])


def markets():
    source = PdfReader(RAW / "directorio_inei.pdf")
    # Filas contrastadas en el directorio de 2016, página física 103.
    items = [
        ("CH","Chao","Asociación de Comerciantes del Mercado Central de Chao","Av. César Vallejo S/N",193,180),
        ("VI","Virú","Mercado Modelo de Virú","Av. Miguel Grau Nº 295",130,130),
        ("TR","Trujillo","Mercado Zonal Palermo (Ex Mayorista)","Jr. Sinchi Roca Nº 1065",180,126),
    ]
    def compact(value):
        normalized=unicodedata.normalize("NFD",value).upper()
        return re.sub(r"[^A-Z0-9]","",normalized)
    page=compact(source.pages[102].extract_text())
    output=[]
    for code, district, name, address, total, occupied in items:
        assert compact(name+address+str(total)+str(occupied)) in page, name
        output.append({"codigo":code,"distrito":district,"mercado_inei_2016":name,"direccion":address,
                       "puestos_fijos":total,"puestos_en_funcionamiento":occupied,"pagina_pdf":103})
    save_csv(DATA / "mercados_cenama_2016.csv", output)


def source_index():
    save_csv(DATA / "fuentes.csv", sorted(INDICE, key=lambda r: r["archivo"]))


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as ex:
        list(ex.map(lambda f: f(), [weather, documents, geography]))
    markets()
    source_index()
