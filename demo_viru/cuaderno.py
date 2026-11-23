"""Empaqueta el expediente interactivo de Codespaces para el cuaderno local."""
import base64
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIST = HERE / "dist"
TITULO = "Vigía · Riesgo de abastecimiento"


def hoja_incrustada(nombre):
    css = (DIST / nombre).read_text(encoding="utf-8")
    if "media/roboto-latin.woff2" in css:
        fuente = base64.b64encode((DIST / "media/roboto-latin.woff2").read_bytes()).decode("ascii")
        css = css.replace("media/roboto-latin.woff2", "data:font/woff2;base64," + fuente)
        licencia = (DIST / "media/Roboto-LICENSE.txt").read_text(encoding="utf-8")
        css = "/*\n" + licencia.replace("*/", "* /") + "\n*/\n" + css
    return "<style>" + css + "</style>"


def script_incrustado(nombre):
    script = (DIST / nombre).read_text(encoding="utf-8")
    return "<script>" + re.sub(r"</script", r"<\\/script", script, flags=re.I) + "</script>"


def html_autonomo():
    html = (DIST / "expediente.html").read_text(encoding="utf-8")
    html = re.sub(r'<link rel="stylesheet" href="([\w.-]+)">',
                  lambda match: hoja_incrustada(match[1]), html)
    patron = r'<script (?:defer )?src="([\w.-]+)"(?: defer)?></script>'
    scripts = "\n".join(script_incrustado(nombre) for nombre in re.findall(patron, html))
    return re.sub(patron, "", html).replace("</body>", scripts + "\n</body>")


def marco():
    contenido = escape(html_autonomo(), quote=True)
    return (f'<iframe title="{TITULO}" sandbox="allow-scripts allow-popups" '
            f'style="width:100%;height:960px;border:0" srcdoc="{contenido}"></iframe>')


def mostrar():
    from IPython.display import HTML, display
    display(HTML(marco()))


if __name__ == "__main__":
    cells = [
        dict(cell_type="markdown", id="inicio", metadata={}, source=[
            "# Vigía · ¿Qué grupo puede proteger su próximo pedido?\n\n",
            "Asume el papel de Riesgos. Lee las fichas y elige qué grupo verificarías antes de revelar a Vigía. ",
            "Después simula la salida del camión y observa qué cambia. Los negocios, los pedidos y los tiempos son simulados.\n\n",
            "Para usar la aplicación a pantalla completa en Codespaces, abre **Puertos / Ports → 8000 → globo**. ",
            "Si abriste el archivo en la página de GitHub, usa el [acceso privado a la demo](https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1)."]),
        dict(cell_type="code", id="expediente", metadata={}, execution_count=1,
             source=["from demo_viru.cuaderno import mostrar\n", "mostrar()"],
             outputs=[dict(output_type="display_data", metadata={},
                           data={"text/html": [marco()], "text/plain": [TITULO]})]),
    ]
    book = dict(nbformat=4, nbformat_minor=5, cells=cells, metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    })
    (HERE.parent / "Prevencion_Mercados.ipynb").write_text(
        json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (HERE.parent / "Demo_Viru.html").write_text(html_autonomo(), encoding="utf-8")
