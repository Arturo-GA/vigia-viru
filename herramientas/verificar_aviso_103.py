"""Verifica las cuatro intersecciones de la prueba histórica en el WFS de SENAMHI."""

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
from runpy import run_path
from urllib.parse import urlencode
from urllib.request import urlopen


RAIZ = Path(__file__).resolve().parents[1]
EVIDENCIA = RAIZ / "docs/fuentes/Aviso_103_Chiclayo.md"
PERU = timezone(timedelta(hours=-5))
WFS = "https://idesep.senamhi.gob.pe/geoserver/g_aviso/ows"
VISOR = "https://www.senamhi.gob.pe/mapas/mapa-avisos-meteorologicos/index.php"
FICHA = "https://www.senamhi.gob.pe/?p=aviso-meteorologico-detalle&a=2025&b=21501&c=00&d=SENA"


def hora_local(valor):
    instante = datetime.fromisoformat(valor.replace("Z", "+00:00"))
    return instante.astimezone(PERU).strftime("%Y-%m-%d %H:%M")


def consultar(mapa, longitud, latitud):
    consulta = urlencode({
        "service": "WFS", "version": "1.0.0", "request": "GetFeature",
        "typeName": "g_aviso:view_aviso", "viewparams": f"qry:103_{mapa}_2025",
        "CQL_FILTER": f"INTERSECTS(geom,POINT({longitud} {latitud}))",
        "propertyName": "gid,nivel,nro_aviso,nro_mapa,fecha_emi,fech_ini,fech_fin",
        "outputFormat": "application/json",
    })
    url = f"{WFS}?{consulta}"
    with urlopen(url, timeout=20) as respuesta:
        capas = json.load(respuesta)["features"]
    if len(capas) != 1:
        raise ValueError(f"{url} devolvió {len(capas)} polígonos para un punto.")
    datos = capas[0]["properties"]
    if (datos["nro_aviso"], datos["nro_mapa"]) != (103, mapa):
        raise ValueError(f"Identificador de aviso o mapa inesperado en {url}")
    return datos, url


def informe():
    mercados = run_path(str(RAIZ / "demo_viru/insumos.py"))["MERCADOS"]
    puntos = [fila for fila in mercados if fila[0] in {"modelo", "balta"}]
    if {fila[0] for fila in puntos} != {"modelo", "balta"} or len(puntos) != 2:
        raise ValueError("Faltan puntos referenciales o hay duplicados en los insumos del caso.")
    lineas = [
        "# Aviso 103 de SENAMHI en dos mercados de Chiclayo",
        "",
        "SENAMHI emitió el aviso nacional el 1 de abril de 2025 y publicó dos mapas diarios. "
        "El nivel máximo nacional fue naranja. Los valores de la tabla proceden de los polígonos "
        "que intersectan el punto referencial de cada mercado (longitud, latitud WGS84). "
        "La hora de emisión no aparece en la ficha. Las horas de vigencia se expresan en hora peruana (UTC−5). "
        f"[Ficha nacional]({FICHA}) · [Puntos utilizados](../../demo_viru/insumos.py).",
        "",
        "| Vigencia local | Mercado | Longitud | Latitud | Etiqueta WFS | ID del polígono | Fuente |",
        "|---|---|---:|---:|---|---:|---|",
    ]
    for mapa in (1, 2):
        for _, nombre, _, _, longitud, latitud, *_ in puntos:
            datos, url = consultar(mapa, longitud, latitud)
            inicio = hora_local(datos["fech_ini"])
            fin = hora_local(datos["fech_fin"])
            visor = f"{VISOR}?av=103&nl=3&mp={mapa}&fc=2025"
            lineas.append(
                f"| {inicio} a {fin} | {nombre} | {longitud} | {latitud} | "
                f"{datos['nivel']} | {datos['gid']} | [Consulta puntual]({url}) · [Mapa]({visor}) |"
            )
    lineas.extend([
        "",
        "Las dos ubicaciones tienen la misma etiqueta en ambos mapas. La ficha nacional enumera "
        "las provincias de posible afectación, incluidas Chiclayo y Virú. Una categoría meteorológica "
        "tiene alcance distinto a una estimación de daños, pérdidas de inventario o probabilidad de inundación del puesto.",
        "",
        "## Evidencia anterior y desenlace",
        "",
        "El 21 de marzo de 2023 un dirigente del Mercado Modelo describió las dificultades de abastecimiento "
        "y la entrada de mercadería por la calle Arica. Ese antecedente estaba disponible al 1 de abril de 2025. "
        "[Testimonio en La Industria de Chiclayo](https://laindustriadechiclayo.pe/noticia/1679428923-se-restablece-ingreso-de-mercaderia-tras-lluvias).",
        "",
        "Solo al terminar la decisión se revela el reporte del 3 de abril de 2025. RPP observó aniegos "
        "en el sector de verduras del Modelo y un comerciante reportó 32 puestos inundados en su área. "
        "La fuente documenta afectación en el Modelo y deja sin determinar el desenlace del mercado José Balta. "
        "[Reporte de RPP](https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048).",
        "",
        "## Reproducción",
        "",
        "Desde la raíz del repositorio, con Python 3 y acceso a internet, ejecutar "
        "`python herramientas/verificar_aviso_103.py`. El servicio geográfico hace la intersección "
        "por punto y devuelve solo sus atributos. El script compara las cuatro respuestas con esta tabla. "
        "Si SENAMHI revisa el archivo, inspeccionar los metadatos antes de regenerarla con `--actualizar`.",
    ])
    return "\n".join(lineas) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actualizar", action="store_true", help="Regenera la evidencia guardada.")
    args = parser.parse_args()
    documento = informe()
    if args.actualizar:
        EVIDENCIA.write_text(documento, encoding="utf-8")
    elif EVIDENCIA.read_text(encoding="utf-8") != documento:
        raise SystemExit("El documento difiere de los datos consultados. Revisar las cuatro filas.")
    print("Cuatro intersecciones verificadas en el servicio oficial SENAMHI.")
