"""Empaqueta la mesa de Chiclayo con sus recursos para uso privado sin servidor."""
import base64
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIST = HERE / "dist"
TITULO = "Vigía · Reserva colectiva de Chiclayo"
DEMO = "https://codespaces.new/Arturo-GA/vigia-viru/tree/reserva-chiclayo?quickstart=1"


def recurso(nombre, tipo):
    datos = base64.b64encode((DIST / nombre).read_bytes()).decode("ascii")
    return f"data:{tipo};base64,{datos}"


def hoja(match):
    css = (DIST / match[1]).read_text(encoding="utf-8")
    if "media/roboto-latin.woff2" in css:
        css = css.replace("media/roboto-latin.woff2", recurso("media/roboto-latin.woff2", "font/woff2"))
        css = "/*" + (DIST / "media/Roboto-LICENSE.txt").read_text(encoding="utf-8") + "*/\n" + css
    return "<style>" + css + "</style>"


def html_autonomo():
    html = (DIST / "reserva.html").read_text(encoding="utf-8")
    html = re.sub(r'<link rel="stylesheet" href="([\w.-]+)">', hoja, html)
    html = html.replace('src="media/almacen.jpg"', 'src="' + recurso("media/almacen.jpg", "image/jpeg") + '"')
    script = (DIST / "reserva.js").read_text(encoding="utf-8")
    return html.replace('<script defer src="reserva.js"></script>', "").replace("</body>", "<script>" + script + "</script></body>")


def marco():
    return f'<iframe title="{TITULO}" sandbox="allow-scripts allow-popups allow-popups-to-escape-sandbox" style="width:100%;height:980px;border:0" srcdoc="{escape(html_autonomo(), quote=True)}"></iframe>'


def mostrar():
    from IPython.display import HTML, display
    display(HTML(marco()))


if __name__ == "__main__":
    cells = [
        dict(cell_type="markdown", id="inicio", metadata={}, source=[
            "# Vigía · Reserva colectiva de Chiclayo\n\n",
            "Empieza en la mesa del comité. Agrega S/20 de la asociación, reduce el cupo y cambia la salida del camión. ",
            "La mesa usa el aviso histórico y una reserva simulada. En Codespaces abre **Puertos / Ports → 8000 → globo** para verla a pantalla completa. ",
            f"[Abrir Codespaces privado]({DEMO}). Al terminar, detén el entorno desde [tus Codespaces](https://github.com/codespaces)."]),
        dict(cell_type="code", id="reserva", metadata={}, execution_count=1,
             source=["from demo_viru.cuaderno import mostrar\n", "mostrar()"],
             outputs=[dict(output_type="display_data", metadata={}, data={"text/html":[marco()], "text/plain":[TITULO]})])]
    book = dict(nbformat=4, nbformat_minor=5, cells=cells, metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
    (HERE.parent / "Prevencion_Mercados.ipynb").write_text(json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE.parent / "Demo_Viru.html").write_text(html_autonomo(), encoding="utf-8")
