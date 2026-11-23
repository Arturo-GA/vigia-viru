"""Extrae exclusivamente indicadores agregados de las cajas municipales (SBS C-1242)."""
import argparse
import csv
import functools
import hashlib
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

import xlrd

HERE = Path(__file__).resolve().parent
MONTHS = "Enero Febrero Marzo Abril Mayo Junio Julio Agosto Setiembre Octubre Noviembre Diciembre".split()
CODES = "en fe ma ab my jn jl ag se oc no di".split()


def clean(value):
    plain = unicodedata.normalize("NFKD", str(value))
    return " ".join("".join(c for c in plain if not unicodedata.combining(c)).upper().split())


def extract(sheet, header, balances):
    banks = {j: clean(c) for j, c in enumerate(sheet.row_values(header))
             if clean(c).startswith("CMAC ") and not clean(c).startswith("CMAC TOTAL")}
    rows = []
    if balances:
        j = next(j for j, bank in banks.items() if bank == "CMAC TRUJILLO")
        start = next(i for i, value in enumerate(sheet.row_values(header)) if "TIPO" in clean(value))
        segment = None
        for i in range(header+1, sheet.nrows):
            values = sheet.row_values(i)
            if clean(values[start]):
                label = clean(values[start]).replace(" ", "").replace("*", "")
                segment = {"MICROEMPRESAS":"micro", "PEQUENASEMPRESAS":"pequena"}.get(label)
            if segment and "ATRASAD" in clean(values[start+1]):
                rows.append(("CMAC TRUJILLO", segment, float(values[j])))
    else:
        for i in range(header + 1, sheet.nrows):
            values = sheet.row_values(i)
            labels = [clean(v) for v in values[:min(banks)]]
            segment = next((s for w, s in [("MICROEMPRESA", "micro"), ("PEQUENAS EMPRESAS", "pequena")]
                            if any("CREDITO" in label and w in label for label in labels)), None)
            if segment:
                rows.extend((bank, segment, values[j]) for j, bank in banks.items() if isinstance(values[j], float))
    return rows


def read_month(period, cache, balances):
    year, month = period
    date = f"{year}-{month:02}"
    code = "C-1228" if balances else "C-1242"
    url = f"https://intranet2.sbs.gob.pe/estadistica/financiera/{year}/{MONTHS[month-1]}/{code}-{CODES[month-1]}{year}.XLS"
    local = cache / f"{date}.xls"
    for attempt in range(3):
        try:
            if not local.exists():
                with urlopen(url, timeout=24) as response:
                    content = response.read()
                if content[:8] != bytes.fromhex("d0cf11e0a1b11ae1"):
                    raise ValueError("respuesta sin firma XLS")
                local.write_bytes(content)
            content = local.read_bytes()
            book = xlrd.open_workbook(file_contents=content)
            sheet = book.sheet_by_index(0)
            header = next(i for i in range(15) if any("CMAC TRUJILLO" in clean(c) for c in sheet.row_values(i)))
            rows = [(date, *row) for row in extract(sheet, header, balances)]
            own = [r for r in rows if r[1] == "CMAC TRUJILLO"]
            assert len(own) == 2 and len(set((r[1],r[2]) for r in rows)) == len(rows), (date, own)
            return (date, url, hashlib.sha256(content).hexdigest(), len(rows)), rows
        except Exception as error:
            if attempt == 2:
                return (date, url, str(error), 0), []
            time.sleep(0.4)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cache", type=Path)
    parser.add_argument("--saldos", action="store_true")
    args = parser.parse_args()
    cache = args.cache / ("C-1228" if args.saldos else "C-1242")
    cache.mkdir(exist_ok=True, parents=True)
    periods = [(y, m) for y in range(2010, 2027) for m in range(1, 13) if (2010, 10) <= (y,m) <= (2026, 9)]
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(functools.partial(read_month, cache=cache, balances=args.saldos), periods))
    for name, header, data in [
        ("fuentes_saldos.csv" if args.saldos else "fuentes_sbs.csv", ["fecha", "url", "sha256_o_error", "filas"], [x for x, _ in results]),
        ("saldos.csv" if args.saldos else "mora.csv", ["fecha", "entidad", "segmento", "atrasados_miles_soles" if args.saldos else "mora_pct"], [row for _, rows in results for row in rows])
    ]:
        with (HERE / name).open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(header)
            writer.writerows(data)
    print(len(results), "meses solicitados,", sum(bool(rows) for _, rows in results), "leídos")
    print([x for x, rows in results if not rows][:6])


if __name__ == "__main__":
    main()
