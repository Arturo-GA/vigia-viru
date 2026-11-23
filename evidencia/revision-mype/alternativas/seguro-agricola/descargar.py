from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests
dest=Path(__file__).resolve().parent
mods={2015:("506-Modulo790","506-Modulo803"),2016:("579-Modulo1124","579-Modulo1137"),
      2017:("615-Modulo1317","615-Modulo1330"),2018:("650-Modulo1453","650-Modulo1466"),
      2019:("701-Modulo1532","701-Modulo1545"),2022:("844-Modulo1740","844-Modulo1752"),
      2023:("922-Modulo1831","922-Modulo1844"),2024:("973-Modulo1896","973-Modulo1909")}
def download(row):
    year,typ,mod=row
    form="SPSS" if year<2017 else ("Stata" if year<2022 else "CSV")
    url=f"https://proyectos.inei.gob.pe/iinei/srienaho/Descarga/{form}/{mod}.zip"
    fname=dest/f"{year}-{typ}.zip"
    if fname.exists():return
    try:
        r=requests.get(url,timeout=55)
        print(year,typ,r.status_code,len(r.content),r.content[:2],flush=True)
        if r.ok and r.content[:2]==b"PK":fname.write_bytes(r.content)
    except requests.RequestException as e:print(year,str(e),flush=True)
jobs=[(y,label,mod) for y,pair in mods.items() for label,mod in zip(["loss","fin"],pair)]
with ThreadPoolExecutor(5) as pool:list(pool.map(download,jobs))
