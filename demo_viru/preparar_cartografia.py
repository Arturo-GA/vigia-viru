"""Prepara el fondo vectorial offline. Requiere mapbox-vector-tile==2.2.0 y shapely."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
from urllib.request import Request, urlopen

import mapbox_vector_tile
from shapely import make_valid, set_precision, union_all
from shapely.geometry import box, mapping, shape
from shapely.ops import linemerge, transform


ROOT = Path(__file__).resolve().parent
BBOX = (-78.85, -8.57, -78.62, -8.37)
VERSION = "20261115_080022_pt"
ZOOM = 13
TILES = 2 ** ZOOM
AGENT = "VigiaViru-Cajathon/1.0 (+https://github.com/Arturo-GA/vigia-viru)"
MAJOR = {"motorway", "trunk", "primary", "secondary", "tertiary"}
MINOR = {"minor", "service", "track", "path"}


def tile(lon, lat):
    return (int((lon + 180) / 360 * TILES),
            int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * TILES))


def classify(layer, attrs):
    category = attrs.get("class", "")
    if layer == "transportation" and category in MAJOR | MINOR:
        return ("road" if category in MAJOR else "street", category, "")
    if layer == "waterway":
        return ("water", category, attrs.get("name", ""))
    if layer == "water" and category in {"lake", "river", "reservoir"}:
        return ("water", category, "")
    if layer in {"landuse", "landcover"}:
        if category in {"farmland", "farm", "orchard", "vineyard"}:
            return ("field", category, "")
        if category in {"residential", "commercial", "industrial"}:
            return ("town", category, "")
    return None


def parts(geom, wanted):
    if geom.is_empty:
        return
    if geom.geom_type == wanted:
        yield geom
    elif hasattr(geom, "geoms"):
        for item in geom.geoms:
            yield from parts(item, wanted)


def tile_data(xy, cache):
    x, y = xy
    cached = cache / f"{VERSION}-{ZOOM}-{x}-{y}.pbf" if cache else None
    if cached and cached.exists():
        data = cached.read_bytes()
    else:
        url = f"https://tiles.openfreemap.org/planet/{VERSION}/{ZOOM}/{x}/{y}.pbf"
        with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=35) as response:
            data = response.read()
        if cached:
            cached.write_bytes(data)
    return x, y, mapbox_vector_tile.decode(data, default_options={"y_coord_down": True})


def quantize(value):
    if isinstance(value, (list, tuple)):
        return [quantize(item) for item in value]
    return round(value, 5)


def build(cache):
    west, south, east, north = BBOX
    x0, y0 = tile(west, north)
    x1, y1 = tile(east, south)
    clip = box(*BBOX)
    groups = defaultdict(list)
    tile_ids = [(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for x, y, table in pool.map(lambda xy: tile_data(xy, cache), tile_ids):
            for layer in ("landuse", "landcover", "water", "waterway", "transportation"):
                details = table.get(layer, {})
                extent = details.get("extent", 4096)
                edge = box(0, 0, extent, extent)

                def wgs84(px, py):
                    lon = (x + px / extent) / TILES * 360 - 180
                    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + py / extent) / TILES))))
                    return lon, lat

                for feature in details.get("features", []):
                    key = classify(layer, feature["properties"])
                    if not key:
                        continue
                    geom = shape(feature["geometry"])
                    wanted = "Polygon" if "Polygon" in geom.geom_type else "LineString"
                    cut = make_valid(geom).intersection(edge)
                    for part in parts(cut, wanted):
                        groups[key + (wanted,)].extend(parts(transform(wgs84, part).intersection(clip), wanted))

    features = []
    for (kind, category, name, wanted), items in sorted(groups.items()):
        # Keep crossings unsplit when joining edges of neighbouring tiles.
        if wanted == "LineString" and len(items) > 1:
            geom = linemerge(items)
        else:
            geom = union_all(items)
        simple = set_precision(geom.simplify(0.000023, preserve_topology=True), 0.00001)
        for part in parts(simple, wanted):
            coords = quantize(mapping(part)["coordinates"])
            if wanted == "Polygon" and (part.area < 0.00000005 or len(set(map(tuple, coords[0]))) < 3):
                continue
            if wanted == "LineString" and len(set(map(tuple, coords))) < 2:
                continue
            props = {"kind": kind, "class": category}
            if name:
                props["name"] = name
            features.append({"type": "Feature", "properties": props,
                             "geometry": {"type": wanted, "coordinates": coords}})
    if not {"road", "street", "water", "town"} <= {f["properties"]["kind"] for f in features}:
        raise ValueError("Faltan capas necesarias en el recorte descargado.")
    return {"type": "FeatureCollection", "bbox": BBOX, "tileVersion": VERSION,
            "attribution": "© OpenStreetMap contributors · OpenFreeMap · © OpenMapTiles",
            "features": features}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Carpeta temporal para conservar las teselas.")
    args = parser.parse_args()
    if args.cache:
        args.cache.mkdir(parents=True, exist_ok=True)
    collection = build(args.cache)
    result = ROOT / "dist" / "cartografia.js"
    data = json.dumps(collection, ensure_ascii=False, separators=(",", ":"))
    result.write_text("window.VIGIA_MAP=" + data + ";\n", encoding="utf-8")
    print(result, result.stat().st_size, Counter(f["properties"]["kind"] for f in collection["features"]))
