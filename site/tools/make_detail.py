"""Build site/detail.json: the zoomed-in map layer (detailed coastline,
suburb boundaries and suburb label points), loaded by the page only when the
map is zoomed in.

Source: ABS ASGS Edition 3 Suburbs and Localities (SAL) 2021, GDA2020
(SAL_2021_AUST_GDA2020_SHP.zip, abs.gov.au, CC BY 4.0). Not committed (100 MB).

Steps (mapshaper from npm, plus pyshp + shapely):
  1. select suburbs within ~25 km of any facility or inside the Sydney /
     Melbourne map views -> sel.geojson (see select() below)
  2. mapshaper SAL.shp snap -dissolve -simplify interval=100 keep-shapes
       -filter-islands min-area=1km2 -o land100.json precision=0.0001
  3. mapshaper sel.geojson snap -simplify interval=60 keep-shapes -innerlines
       -o lines_60.json precision=0.0001
  4. mapshaper sel.geojson -points inner -o labels.json precision=0.0001
  5. python3 make_detail.py land100.json lines_60.json labels.json site/detail.json

Coordinates are stored as integers (degrees x 1e4, about 10 m), first point
absolute and the rest as deltas: [lon0, lat0, dlon1, dlat1, ...].
"""
import json, sys


def enc(coords):
    out, px, py = [], 0, 0
    for i, (x, y) in enumerate(coords):
        ix, iy = round(x * 1e4), round(y * 1e4)
        out += [ix, iy] if i == 0 else [ix - px, iy - py]
        px, py = ix, iy
    return out


def rings(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon": return c
    if t == "MultiPolygon": return [r for p in c for r in p]
    if t == "LineString": return [c]
    if t == "MultiLineString": return c
    return []


def geoms(path):
    d = json.load(open(path))
    if "features" in d: return [f["geometry"] for f in d["features"]]
    return d.get("geometries", [])


def main(land, lines, labels, out):
    L = [enc(r) for g in geoms(land) for r in rings(g) if len(r) > 3]
    S = [enc(r) for g in geoms(lines) for r in rings(g) if len(r) > 1]
    P = sorted({(f["properties"]["n"], round(f["geometry"]["coordinates"][0], 4), round(f["geometry"]["coordinates"][1], 4))
                for f in json.load(open(labels))["features"]})
    json.dump({"source": "ABS ASGS Ed. 3 Suburbs and Localities 2021 (CC BY 4.0)",
               "land": L, "lines": S, "labels": [list(p) for p in P]},
              open(out, "w"), separators=(",", ":"))


if __name__ == "__main__":
    main(*sys.argv[1:5])
