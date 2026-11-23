"""Recalcula cifras y decisiones documentales. Python 3, sin descargas."""
import csv
import json
from datetime import datetime
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def variacion(anterior, actual):
    return (100 * (actual - anterior) / anterior).quantize(Decimal("0.01"))


def main():
    with (ROOT / "extraccion_sechura.csv").open(encoding="utf-8", newline="") as fh:
        cosecha = {r["mes"]: (Decimal(r["2022"]), Decimal(r["2023"])) for r in csv.DictReader(fh)}
    febrero_marzo = tuple(sum(cosecha[m][i] for m in ("febrero", "marzo")) for i in (0, 1))
    print("Manojos extraídos, febrero-marzo 2022 y 2023:", *febrero_marzo)
    print("Variación febrero-marzo:", variacion(*febrero_marzo), "%")
    print("Variación abril:", variacion(*cosecha["abril"]), "%")
    print("Control enero-abril:", variacion(*(sum(f[i] for f in cosecha.values()) for i in (0, 1))), "%")

    aviso = datetime.fromisoformat("2025-01-27T11:00:00-05:00")
    lluvia = datetime.fromisoformat("2025-01-27T20:00:00-05:00")
    print("Horas entre emisión y comienzo de la lluvia distrital en Juliaca:", (lluvia-aviso).total_seconds()/3600)

    expediente = json.loads((ROOT / "expedientes.json").read_text(encoding="utf-8"))
    acuerdos = 0
    for caso in expediente:
        # Criterio propuesto para fondos de una operación física específica.
        # null indica falta de documento en la ficha, no imposibilidad real.
        pruebas = caso["pruebas_para_operar"]
        decision = "comprometer" if all(v is True for v in pruebas.values()) else "condicionar"
        acuerdos += decision == caso["decision_llm"]
        print(f"{caso['caso']}: regla={decision}, LLM={caso['decision_llm']}")
    print(f"Coincidencias sobre el desembolso: {acuerdos}/{len(expediente)}")


if __name__ == "__main__":
    main()
