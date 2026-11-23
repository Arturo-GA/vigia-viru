"""Empaqueta la misma aplicación del puerto privado para un cuaderno o navegador local."""
import base64
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIST = HERE / "dist"


def recurso_incrustado(nombre):
    archivo = DIST / "media" / nombre
    tipo = {".woff2": "font/woff2", ".jpg": "image/jpeg"}[archivo.suffix]
    return "data:" + tipo + ";base64," + base64.b64encode(archivo.read_bytes()).decode("ascii")


def hoja_incrustada(nombre):
    css = (DIST / nombre).read_text(encoding="utf-8")
    if "roboto-latin.woff2" in css:
        licencia = (DIST / "media/Roboto-LICENSE.txt").read_text(encoding="utf-8")
        css = "/*\n" + licencia.replace("*/", "* /") + "\n*/\n" + css
    return "<style>" + css + "</style>"


def pagina_incrustada(nombre):
    page = (DIST / nombre).read_text(encoding="utf-8")
    if nombre == "general.html":
        images = {p.stem: recurso_incrustado(p.name)
                  for p in sorted((DIST / "media").glob("*.jpg"))}
        page = page.replace('<script src="datos.js">', '<script>window.VIGIA_IMAGES = ' +
                            json.dumps(images) + '</script><script src="datos.js">')
    page = re.sub(r'<link rel="stylesheet" href="([\w.-]+)">',
                  lambda match: hoja_incrustada(match[1]), page)
    page = re.sub(r'url\(["\']?media/([\w.-]+\.woff2)["\']?\)',
                  lambda match: 'url("' + recurso_incrustado(match[1]) + '")', page)
    page = re.sub(r'src="media/([\w.-]+\.jpg)"',
                  lambda match: 'src="' + recurso_incrustado(match[1]) + '"', page)
    page = re.sub(r'<script src="([\w.-]+)"></script>',
                  lambda match: "<script>" + (DIST / match[1]).read_text(encoding="utf-8") + "</script>", page)
    page = re.sub(r'data-vista="(\w+)" href="[\w.-]+"', r'data-vista="\1" href="#vista-\1"', page)
    page = page.replace("</body>", """<script>
document.querySelectorAll('a[data-vista]').forEach(link => link.addEventListener('click', event => {
  event.preventDefault();
  parent.postMessage({vigiaVista: link.dataset.vista}, '*');
}));
</script></body>""")
    return page


def html_autonomo():
    vistas = {"comparacion": pagina_incrustada("index.html"), "general": pagina_incrustada("general.html")}
    datos = json.dumps(vistas, ensure_ascii=False).replace("<", r"\u003c")
    return """<!doctype html><html lang="es-PE"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vigía · Prueba comparativa de Chiclayo</title>
<style>html,body,iframe{margin:0;width:100%;height:100%;border:0;display:block}</style></head>
<body><iframe id="vista" title="Comparación de Excel y Vigía"></iframe>
<script type="application/json" id="paginas">""" + datos + """</script>
<script>
const vistas = JSON.parse(document.getElementById('paginas').textContent);
const marco = document.getElementById('vista');
function abrir(nombre) {
  if (!Object.hasOwn(vistas, nombre)) return;
  marco.title = nombre === 'general' ? 'Simulador general de prevención' : 'Comparación de Excel y Vigía';
  marco.srcdoc = vistas[nombre];
}
window.addEventListener('message', event => {
  if (event.source === marco.contentWindow && event.data) abrir(event.data.vigiaVista);
});
abrir('comparacion');
</script></body></html>"""


def marco():
    return '<iframe title="Prueba comparativa de Chiclayo" sandbox="allow-scripts allow-popups" style="width:100%;height:900px;border:0" srcdoc="'+escape(html_autonomo(),quote=True)+'"></iframe>'

def mostrar():
    from IPython.display import HTML, display
    display(HTML(marco()))

if __name__ == "__main__":
    cells = [
        dict(cell_type="markdown",id="inicio",metadata={},source=[
            "# Vigía · ¿Dónde actuar en Chiclayo antes de la lluvia?\n\n",
            "La aplicación de abajo compara dos criterios en Excel y la recomendación de Vigía para el aviso 103 de abril de 2025. Los dos mercados son reales. Los importes, las condiciones de las ofertas y la cartera son simulados.\n\n",
            "Empieza en **Sin aporte** y elige **Carta y ficha técnica**. Compara qué recomienda cada método y cuánto tiempo queda. **Abrir el simulador general** lleva a la vista de tres mercados. También puedes abrir **Puertos (Ports)** y pulsar el globo del puerto **8000** para ver la misma prueba a pantalla completa."]),
        dict(cell_type="code",id="comite",metadata={},execution_count=1,source=["from demo_viru.cuaderno import mostrar\n","mostrar()"],
             outputs=[dict(output_type="display_data",metadata={},data={"text/html":[marco()],"text/plain":["Vigía · Prueba comparativa de Chiclayo"]})])]
    book=dict(nbformat=4,nbformat_minor=5,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},cells=cells)
    (HERE.parent/"Prevencion_Mercados.ipynb").write_text(json.dumps(book,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    (HERE.parent/"Demo_Viru.html").write_text(html_autonomo(),encoding="utf-8")
