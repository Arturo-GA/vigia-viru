"""Recupera las fuentes públicas para verificar o actualizar el ensayo."""
from pathlib import Path
from urllib.request import urlopen

root = Path(__file__).resolve().parent
for i,start in enumerate([1777,1787,1797]):
    codes="-".join(f"PN{n:05d}AM" for n in range(start,min(1799,start+10)))
    url=f"https://estadisticas.bcrp.gob.pe/estadisticas/series/api/{codes}/json/2007-1/2025-12"
    with urlopen(url, timeout=60) as resp:
        (root/f"bcrp{i}.json").write_bytes(resp.read())
with urlopen("https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices",timeout=60) as resp:
    (root/"noaa_sstoi.txt").write_bytes(resp.read())
