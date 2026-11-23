"""Cruza las fuentes de Provías, SBS e INDECI. Uso: python verificar.py --cache carpeta"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import unicodedata
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
VIAS = "https://gis.proviasdes.gob.pe/server/rest/services/Emergencias_Viales_1/MapServer/0"
GEO = "https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0"
SBS = "https://intranet2.sbs.gob.pe/estadistica/financiera/{0}/Setiembre/C-1234-se{0}.XLS"
CAMPOS = ["SCAMIRURAL_AFECTA", "SCAMIRURAL_DESTRU", "SCARRE_AFECTA", "SCARRE_DESTRU", "SPUENTE_AFECTA", "SPUENTE_DESTRU"]
NORTE = {"TUMBES", "PIURA", "LAMBAYEQUE", "LA LIBERTAD", "ANCASH", "CAJAMARCA", "AMAZONAS", "SAN MARTIN"}
CASOS = {36083, 36349, 36382}


def nombre(texto):
    return "".join(c for c in unicodedata.normalize("NFD", str(texto).upper().strip()) if not unicodedata.combining(c))


def fecha(valor):
    return datetime.fromtimestamp(valor / 1000, timezone.utc).date() if valor is not None else None


def escribir(nombre_archivo, filas):
    with (ROOT / nombre_archivo).open("w", newline="", encoding="utf-8") as archivo:
        out = csv.DictWriter(archivo, list(filas[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(filas)


def leer_url(url, params):
    with urlopen(url + "?" + urlencode(params), timeout=90) as respuesta:
        obj = json.load(respuesta)
    if "error" in obj:
        raise ValueError(obj["error"])
    return obj


def leer_capa(servicio, condicion, campos):
    filas = []
    while True:
        lote = leer_url(servicio + "/query", dict(where=condicion, f="json", outFields=campos,
                        orderByFields="OBJECTID", returnGeometry="false", resultOffset=len(filas), resultRecordCount=2000))
        bloque = [f["attributes"] for f in lote["features"]]
        filas.extend(bloque)
        if not lote.get("exceededTransferLimit"):
            return filas
        if not bloque:
            raise ValueError("El servidor anunció más filas y devolvió un lote vacío.")


def cache_json(path, cargar):
    if not path.exists():
        path.write_text(json.dumps(cargar(), ensure_ascii=False), encoding="utf-8")
    return json.loads(path.read_text(encoding="utf-8"))


def carteras(cache, trazas):
    import xlrd
    creditos = defaultdict(float)
    for anio in (2023, 2024):
        ruta = cache / f"SBS-{anio}-09.xls"
        url = SBS.format(anio)
        if not ruta.exists():
            with urlopen(url, timeout=90) as respuesta:
                ruta.write_bytes(respuesta.read())
        hoja = xlrd.open_workbook(str(ruta)).sheet_by_index(0)
        cab = next(i for i in range(12) if nombre(hoja.cell_value(i, 0)) == "EMPRESA")
        col = next(i for i, v in enumerate(hoja.row_values(cab)) if "CREDITOS DIRECTOS" in nombre(v)) + 2
        assert nombre(hoja.cell_value(cab + 1, col)) == "TOTAL"
        entidad = dep = prov = ""
        oficinas = 0
        for i in range(cab + 2, hoja.nrows):
            r = hoja.row_values(i)
            if r[0]:
                entidad = nombre(r[0])
            if entidad != "CMAC TRUJILLO" or not isinstance(r[4], float):
                continue
            if r[1]:
                dep = nombre(r[1])
            if r[2]:
                prov = nombre(r[2])
            creditos[anio, dep, prov] += float(r[col] or 0)
            oficinas += 1
        assert oficinas > 0
        trazas.append(dict(fuente=f"SBS {anio}-09", url=url, filas=oficinas, contenido="XLS original; filas de oficinas CMAC Trujillo", sha256=hashlib.sha256(ruta.read_bytes()).hexdigest()))
    return creditos


def huella(fuente, url, filas, campos, trazas):
    seleccion = [{k: r.get(k) for k in campos} for r in sorted(filas, key=lambda r: int(r["OBJECTID"]))]
    datos = json.dumps(seleccion, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    trazas.append(dict(fuente=fuente, url=url, filas=len(filas), contenido="JSON canónico de " + ",".join(campos), sha256=hashlib.sha256(datos).hexdigest()))


def verificar(cache, carpeta_geo):
    cache.mkdir(parents=True, exist_ok=True)
    carpeta_geo.mkdir(parents=True, exist_ok=True)
    trazas = []
    sbs = carteras(cache, trazas)
    fuentes_geo = defaultdict(list)
    control_geo = []
    campos_geo = ["OBJECTID", "IDE_SINPAD", "FECHA", "COD_UBIGEO", "DEPARTAMENTO", "PROVINCIA", "DISTRITO", "FENOMENO"] + CAMPOS
    for anio in (2024, 2025):
        condicion = f"ANHO='{anio}'"
        filas = cache_json(carpeta_geo / f"geo_{anio}.json", lambda: leer_capa(GEO, condicion, ",".join(campos_geo)))
        huella(f"GEOSINPAD {anio}", GEO, filas, campos_geo, trazas)
        control_geo.append(dict(anio=anio, filas=len(filas),
            filas_con_dano_vial=sum(any((r[k] or 0) > 0 for k in CAMPOS) for r in filas),
            filas_con_algun_campo_vial_nulo=sum(any(r[k] is None for k in CAMPOS) for r in filas)))
        for r in filas:
            lugar = tuple(nombre(str(r[k] or "").split(". ", 1)[-1]) for k in ("DEPARTAMENTO", "PROVINCIA", "DISTRITO"))
            fuentes_geo[(fecha(r["FECHA"]), *lugar)].append(r)

    meta = cache_json(cache / "provias_metadatos.json", lambda: leer_url(VIAS, {"f": "json"}))
    dominios = {f["name"]: {v["code"]: v["name"] for v in f["domain"]["codedValues"]}
                for f in meta["fields"] if f.get("domain") and f["domain"].get("codedValues")}
    campos_v = ["OBJECTID", "DEPARTAMENTO", "PROVINCIA", "DISTRITO", "COD_RUTA", "CLASE", "TIPO", "PROGRESIVA_INICIAL", "PROGRESIVA_FINAL",
                "FECHA_OCURRENCIA", "FECHA_OCURRENCIA_UTC", "FECHA_REPORTE", "FECHA_REHABILITACION"]
    vias = cache_json(cache / "provias_viales.json", lambda: leer_capa(VIAS, "1=1", ",".join(campos_v)))
    if isinstance(vias, dict):
        if vias.get("exceededTransferLimit"):
            raise ValueError("La copia local de Provías está incompleta.")
        vias = [f["attributes"] for f in vias["features"]]
    vias = [r for r in vias if fecha(r["FECHA_OCURRENCIA"]) and fecha(r["FECHA_OCURRENCIA"]).year in (2024, 2025)]
    huella("Provías 2024–25", VIAS, vias, campos_v, trazas)

    provincias = Counter()
    conteos = Counter()
    expedientes = []
    for r in sorted(vias, key=lambda f: f["OBJECTID"]):
        dia = fecha(r["FECHA_OCURRENCIA"])
        dep = nombre(dominios["DEPARTAMENTO"][r["DEPARTAMENTO"]])
        prov, dist = [nombre(r[k]) for k in ("PROVINCIA", "DISTRITO")]
        creditos = sbs[dia.year - 1, dep, prov]
        if r["CLASE"] != "EV" or creditos <= 0:
            continue
        tipo = r["TIPO"]
        provincias[(dep, prov, dia.year, tipo)] += 1
        conteos[("peru_con_oficina", tipo)] += 1
        if dep in NORTE:
            conteos[("norte_con_oficina", tipo)] += 1
        if r["OBJECTID"] in CASOS:
            dia_utc = fecha(r["FECHA_OCURRENCIA_UTC"])
            geo = fuentes_geo[dia, dep, prov, dist]
            expedientes.append(dict(id_provias=r["OBJECTID"], departamento=dep, provincia=prov, distrito=dist,
                fecha_ocurrencia=dia, fecha_reporte=fecha(r["FECHA_REPORTE"]), fecha_rehabilitacion=fecha(r["FECHA_REHABILITACION"]),
                ruta=r["COD_RUTA"], km_inicio=r["PROGRESIVA_INICIAL"], km_fin=r["PROGRESIVA_FINAL"], causa=dominios["TIPO"][tipo],
                saldo_sbs_previo_millones_soles=round(creditos / 1000, 2), filas_geo_dia_distrito=len(geo),
                filas_geo_con_dano_vial=sum(any((i[k] or 0) > 0 for k in CAMPOS) for i in geo),
                dia_alternativo_utc=dia_utc, filas_geo_dia_alt=len(fuentes_geo[dia_utc, dep, prov, dist])))
    assert {r["id_provias"] for r in expedientes} == CASOS
    escribir("expedientes.csv", expedientes)
    escribir("provincias.csv", [dict(departamento=d, provincia=p, anio=y, codigo_causa=t, causa=dominios["TIPO"][t], fichas=n)
                                 for (d, p, y, t), n in sorted(provincias.items())])
    escribir("causas.csv", [dict(nivel=l, codigo_causa=t, causa=dominios["TIPO"][t], fichas=n)
                             for (l, t), n in sorted(conteos.items())])
    escribir("fuentes.csv", trazas)
    escribir("control_geosinpad.csv", control_geo)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, required=True, help="Carpeta para las copias públicas fuera del repositorio")
    parser.add_argument("--cache-geo", type=Path, help="Opcional, si los dos JSON de INDECI se guardan en otra carpeta")
    args = parser.parse_args()
    verificar(args.cache, args.cache_geo or args.cache)
