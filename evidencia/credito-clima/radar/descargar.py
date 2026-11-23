"""Descarga únicamente los recortes públicos de Sen1Floods11 que usa la prueba."""
import argparse
import csv
import hashlib
import json
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

URL = "https://storage.googleapis.com/sen1floods11/v1.1/"
CAPAS = ("S1Hand", "LabelHand", "JRCWaterHand", "S1OtsuLabelHand")
LATINOAMERICA = {"Bolivia", "Paraguay", "Colombia"}


def descargar(url, archivo):
    if archivo.is_file():
        return
    for intento in range(3):
        try:
            with urlopen(url, timeout=60) as respuesta:
                contenido = respuesta.read()
            archivo.write_bytes(contenido)
            return
        except OSError:
            if intento == 2:
                raise
            time.sleep(2 ** intento)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    carpeta = parser.parse_args().cache
    carpeta.mkdir(parents=True, exist_ok=True)
    grupos = {}
    for split in ("train", "bolivia", "test"):
        nombre = f"flood_{split}_data.csv"
        archivo = carpeta / nombre
        descargar(URL + "splits/flood_handlabeled/" + nombre, archivo)
        with archivo.open(encoding="utf-8-sig") as filas:
            grupos[split] = sorted({fila[0].strip().split("_S1Hand")[0] for fila in csv.reader(filas) if fila})
    por_pais = defaultdict(list)
    for chip in grupos["train"]:
        pais = chip.split("_")[0]
        if pais not in LATINOAMERICA:
            por_pais[pais].append(chip)
    entrenamiento = []
    for pais in sorted(por_pais):
        orden = sorted(por_pais[pais], key=lambda chip: hashlib.sha256(("VigiaSAR1" + chip).encode()).hexdigest())
        entrenamiento.extend(orden[:4])
    manifiesto = {"entrenamiento": entrenamiento, "Bolivia": grupos["bolivia"],
                  "Paraguay": [chip for chip in grupos["test"] if chip.startswith("Paraguay_")]}
    assert len(manifiesto["Bolivia"]) == 15 and entrenamiento
    tareas = []
    for grupo, chips in manifiesto.items():
        for chip in chips:
            for capa in CAPAS:
                if grupo == "entrenamiento" and capa == "S1OtsuLabelHand":
                    continue
                nombre = f"{chip}_{capa}.tif"
                tareas.append((URL + f"data/flood_events/HandLabeled/{capa}/{nombre}", carpeta / nombre))
    with ThreadPoolExecutor(max_workers=10) as pool:
        list(pool.map(lambda tarea: descargar(*tarea), tareas))
    (carpeta / "muestra.json").write_text(json.dumps(manifiesto, indent=2), encoding="utf-8")
    print({grupo:len(chips) for grupo,chips in manifiesto.items()}, len(tareas), "archivos raster")


if __name__ == "__main__":
    main()
