"""Compara acceso a la declaración de ruta con el mismo reloj de 60 minutos."""
import json
from collections import Counter

from preparar import HERE, cohort, ensayo, run


def main():
    snapshot = (HERE / "dist" / "datos.js").read_text(encoding="utf-8").strip()
    saved = json.loads(snapshot.removeprefix("window.VIRU_DATA=").removesuffix(";"))
    geo = ensayo.Corridor()
    totals = Counter()
    seeds = range(900000, 900500)
    for seed in seeds:
        rows = cohort(seed, geo)
        for method in ("district", "stock", "model"):
            totals[method] += run(rows, method, saved["weights"])["urgent"]

        unknown = [dict(row, route="desconocida") for row in rows]
        blind = run(unknown, "model", saved["weights"])
        assert blind["ids"] == run(rows, "stock", saved["weights"])["ids"]
        totals["model_unknown"] += blind["urgent"]

        # Los plazos y el turno empiezan con la alerta, incluida la recogida de datos.
        for delay in (5, 15):
            delayed = [dict(row, deadline=row["deadline"] - delay) for row in rows]
            served = run(delayed, "model", saved["weights"], budget=60 - delay)
            totals[f"model_after_{delay}_min"] += served["urgent"]

    for method in ("district", "stock", "model"):
        assert totals[method] / len(seeds) == saved["benchmark"]["60"][method]
    for label, count in totals.items():
        print(f"{label:>20}  {count / len(seeds):.3f}")


if __name__ == "__main__":
    main()
