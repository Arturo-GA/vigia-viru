"""Empaqueta la misma aplicación del puerto privado para un cuaderno o navegador local."""
import base64
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent

def html_autonomo():
    dist = HERE / "dist"
    page = (dist / "index.html").read_text(encoding="utf-8")
    css = (dist / "estilo.css").read_text(encoding="utf-8")
    page = page.replace('<link rel="stylesheet" href="estilo.css">', f"<style>{css}</style>")
    images = {p.stem:"data:image/jpeg;base64,"+base64.b64encode(p.read_bytes()).decode("ascii") for p in sorted((dist / "media").glob("*.jpg"))}
    page = page.replace('<script src="datos.js">', '<script>window.VIGIA_IMAGES = '+json.dumps(images)+'</script><script src="datos.js">')
    for script in ("datos.js", "cartografia.js", "motor.js", "mapa.js", "app.js"):
        code = (dist / script).read_text(encoding="utf-8")
        page = page.replace(f'<script src="{script}"></script>', f"<script>{code}</script>")
    return page

def marco():
    return '<iframe title="Comité de prevención de Vigía" sandbox="allow-scripts allow-popups" style="width:100%;height:900px;border:0" srcdoc="'+escape(html_autonomo(),quote=True)+'"></iframe>'

def mostrar():
    from IPython.display import HTML, display
    display(HTML(marco()))

if __name__ == "__main__":
    cells = [
        dict(cell_type="markdown",id="inicio",metadata={},source=[
            "# Vigía · Antes de que se inunde un mercado\n\n",
            "Si el agua malogra los productos de un puesto, el comerciante puede quedarse sin dinero para comprar mercadería y pagar su préstamo. En esta demo decides cómo podría ayudar Caja Trujillo con S/ 1 200 y 48 horas.\n\n",
            "Si GitHub te muestra este cuaderno en el editor, abre **Puertos (Ports)** en el panel inferior y pulsa el **globo de la fila 8000**. En la pantalla **¿Dónde invertir antes de la lluvia?**, prueba **Solo prevención** y luego **Aporte del proveedor**. Mira cuánto pagaría la Caja en cada caso."]),
        dict(cell_type="code",id="comite",metadata={},execution_count=1,source=["from demo_viru.cuaderno import mostrar\n","mostrar()"],
             outputs=[dict(output_type="display_data",metadata={},data={"text/html":[marco()],"text/plain":["Vigía · Comité de prevención"]})])]
    book=dict(nbformat=4,nbformat_minor=5,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},cells=cells)
    (HERE.parent/"Vigia_Viru.ipynb").write_text(json.dumps(book,ensure_ascii=False,indent=1)+"\n",encoding="utf-8")
    (HERE.parent/"Demo_Viru.html").write_text(html_autonomo(),encoding="utf-8")
