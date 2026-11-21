"""Empaqueta la mesa existente para el navegador o para el visor de cuadernos."""
import json
from html import escape
from pathlib import Path


HERE = Path(__file__).resolve().parent


def html_autonomo():
    dist = HERE / "dist"
    page = (dist / "index.html").read_text(encoding="utf-8")
    css = (dist / "estilo.css").read_text(encoding="utf-8")
    page = page.replace('<link rel="stylesheet" href="estilo.css">', f"<style>{css}</style>")
    for script in ("datos.js", "app.js"):
        page = page.replace(f'<script src="{script}" defer></script>', "")
        code = (dist / script).read_text(encoding="utf-8")
        page = page.replace("</body>", f"<script>{code}</script></body>")
    return page


def marco_mesa():
    focus = """<script>document.querySelector('[data-case="V19"]')?.click();</script>"""
    page = html_autonomo().replace("</body>", focus + "</body>")
    return ('<iframe title="Mesa de atención de Virú" sandbox="allow-scripts allow-popups" '
            'style="width:100%;height:840px;border:0" '
            f'srcdoc="{escape(page, quote=True)}"></iframe>')


def mostrar_mesa():
    from IPython.display import HTML, display
    display(HTML(marco_mesa()))


def actualizar_cuaderno():
    path = HERE.parent / "Vigia_Viru.ipynb"
    book = json.loads(path.read_text(encoding="utf-8"))
    cell = next(cell for cell in book["cells"] if cell["id"] == "mesa")
    cell["source"] = ["from demo_viru.cuaderno import mostrar_mesa\n", "mostrar_mesa()"]
    cell["outputs"][0]["data"]["text/html"] = [marco_mesa()]
    path.write_text(json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    actualizar_cuaderno()
