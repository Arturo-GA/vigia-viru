"""Regenera la guía de la demo y el concepto Word. Requiere ReportLab, Pillow y python-docx."""
import os
import re
from pathlib import Path

from PIL import Image, ImageOps
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
MEDIA = HERE.parent / "demo_viru" / "dist" / "media"
REPO = "https://github.com/Arturo-GA/vigia-viru"
QUICK = "https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1"
OFF = "https://github.com/codespaces"
BILL = "https://docs.github.com/en/billing/concepts/product-billing/github-codespaces"
DOCS = REPO + "/blob/main/docs/"
W, H = A4
X, WIDTH = 43, W - 86
INK, MUTED = "#241D1D", "#585251"
RED, DEEP, YELLOW = "#FF0901", "#AA1E18", "#FFC200"
PALE, RULE = "#FFF6D9", "#DFDAD8"
FONT, BOLD = "Helvetica", "Helvetica-Bold"
FONT_LABEL = "Arial"
local_fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
for family, regular, bold in [
    ("Roboto", "Roboto-Regular.ttf", "Roboto-Bold.ttf"),
    ("Arial", "arial.ttf", "arialbd.ttf"),
]:
    if (local_fonts/regular).is_file() and (local_fonts/bold).is_file():
        FONT, BOLD, FONT_LABEL = family, family+"-Bold", family
        pdfmetrics.registerFont(TTFont(FONT, str(local_fonts/regular)))
        pdfmetrics.registerFont(TTFont(BOLD, str(local_fonts/bold)))
        break


class Guide:
    def __init__(self):
        self.c = Canvas(str(HERE / "Guia_Vigia_Viru.pdf"), pagesize=A4)
        self.c.setTitle("Vigía | Guía para decidir dónde invertir antes de la lluvia")
        self.c.setAuthor("Equipo Vigía · Cajathón 2026")
        self.number = 0

    def rect(self, x, y, w, h, color, radius=0):
        self.c.setFillColor(colors.HexColor(color))
        self.c.roundRect(x, H - y - h, w, h, radius, fill=1, stroke=0)

    def text(self, x, y, message, size=11, color=INK, bold=False):
        self.c.setFillColor(colors.HexColor(color))
        self.c.setFont(BOLD if bold else FONT, size)
        self.c.drawString(x, H-y-size, message)

    def body(self, y, message, x=X, width=WIDTH, size=11.3, leading=16.5, bold=False, color=INK):
        for line in simpleSplit(message, BOLD if bold else FONT, size, width):
            self.text(x, y, line, size, color, bold)
            y += leading
        return y

    def page(self, section, title, intro):
        self.number += 1
        self.rect(0, 0, W, 5, RED)
        self.rect(W-72, 0, 72, 5, YELLOW)
        self.text(X, 28, "Vigía", 20, DEEP, True)
        self.text(X + 68, 38, "CAJATHÓN 2026    /    RIE-01", 8, MUTED, True)
        self.text(X, 84, section.upper(), 9.6, DEEP, True)
        y = self.body(105, title, size=27, leading=32, bold=True)
        return self.body(y+9, intro, size=12.1, leading=18.1, color=MUTED) + 20

    def finish(self, bottom):
        if bottom > 781:
            raise ValueError(f"La página {self.number} invade el pie: {bottom}")
        self.rect(X, 789, WIDTH, 0.7, RULE)
        self.text(X, 803, "Propuesta del equipo Vigía   /   Cajathón 2026", 9, MUTED)
        self.text(W-X-15, 802, f"{self.number:02d}", 9, DEEP, True)
        self.c.showPage()

    def paragraph(self, y, title, body):
        y = self.body(y, title, size=13.8, leading=18, bold=True)
        return self.body(y + 3, body) + 15

    def callout(self, y, title, body):
        lines = simpleSplit(body, FONT, 11, WIDTH-35)
        height = 38 + len(lines)*16 + 10
        self.rect(X, y, WIDTH, height, PALE, 7)
        self.rect(X, y+8, 3, height-16, RED)
        self.text(X+16, y+11, title, 12.5, DEEP, True)
        self.body(y+32, body, x=X+16, width=WIDTH-35, size=11, leading=16)
        return y+height+16

    def url(self, y, url):
        ratio = min(1, WIDTH/pdfmetrics.stringWidth(url, FONT, 10.3))
        height = 10.3*ratio
        self.text(X, y, url, height, DEEP)
        self.c.linkURL(url, (X, H-y-height-3, W-X, H-y+2), thickness=0)
        return y+21

    def link(self, y, label, url):
        self.text(X, y, label, 10.8, DEEP, True)
        self.c.linkURL(url, (X, H-y-14, W-X, H-y+2), thickness=0)
        return y+20

    def table(self, y, widths, header, rows):
        for idx, row in enumerate([header, *rows]):
            is_header = idx == 0
            size = 10.1 if is_header else 10.7
            family = BOLD if is_header else FONT
            cells = [simpleSplit(value, family, size, width-16) for value, width in zip(row, widths)]
            height = 17 + 14*max(map(len, cells))
            self.rect(X, y, WIDTH, height, DEEP if is_header else ("#F7F7F8" if idx % 2 else "#FFFFFF"))
            x = X
            for lines, width in zip(cells, widths):
                for i, line in enumerate(lines):
                    self.text(x+8, y+8+14*i, line, size, "#FFFFFF" if is_header else INK, is_header)
                x += width
            self.rect(X, y+height-0.5, WIDTH, .5, RULE)
            y += height
        return y+14

    def image(self, y, path, limit, bottom_trim=0):
        with Image.open(path) as source:
            pic = source.crop((0, 0, source.width, source.height-bottom_trim)).convert("RGB")
        scale = min(WIDTH / pic.width, limit / pic.height)
        w, h = pic.width * scale, pic.height * scale
        x = X+(WIDTH-w)/2
        self.rect(x-1, y-1, w+2, h+2, RULE)
        self.c.drawImage(ImageReader(pic), x, H-y-h, width=w, height=h)
        return y+h+10

    def photo(self, y, file, title, note):
        with Image.open(MEDIA / file) as source:
            pic = ImageOps.fit(source.convert("RGB"), (390, 212), method=Image.Resampling.LANCZOS)
        self.c.drawImage(ImageReader(pic), X, H-y-83, width=148, height=83)
        self.text(X+162, y+2, title, 12.7, DEEP, True)
        self.body(y+23, note, x=X+162, width=WIDTH-162, size=10.7, leading=14.8)
        return y+99

    def workflow(self, y, steps):
        gap = 19
        width = (WIDTH - (len(steps)-1)*gap) / len(steps)
        for index, (actor, action) in enumerate(steps):
            x = X + index*(width+gap)
            self.rect(x, y, width, 52, PALE if index == 0 else "#F5F4F3", 5)
            self.text(x+8, y+7, actor, 10.8, DEEP, True)
            self.body(y+24, action, x=x+8, width=width-16, size=9.5, leading=11.8)
            if index < len(steps)-1:
                self.text(x+width+5, y+11, "›", 17.5, DEEP, True)
        return y+69


def make_pdf():
    g = Guide()
    y = g.page("Guía de uso", "¿Dónde actuar antes de la lluvia?",
               "Imagina que integras el comité de Riesgos de Caja Trujillo. Tienes S/ 1 200 y un día para decidir si ayudas a proteger mercadería en dos mercados de Chiclayo. También puedes reservar el presupuesto.")
    y = g.image(y, HERE/"chiclayo.png", 286, bottom_trim=22)
    y = g.paragraph(y, "Tu primera decisión", "Abre la demo y cambia «Sin aporte» por «Carta y ficha técnica». Compara el mercado elegido y cuánto desembolsaría la Caja. Después prueba «Quedan 23 horas». Una hora puede cambiar la recomendación.")
    y = g.callout(y, "Qué representa esta prueba", "El aviso de SENAMHI y las ubicaciones son reales. Los créditos, el riesgo local, los precios y las ofertas son simulados. La demo plantea una recomendación para Riesgos. La Caja tendría que identificar quién podría autorizar un gasto o coordinarlo con un aliado.")
    y = g.url(y, QUICK)
    g.finish(y)

    y = g.page("Acceso privado", "Cómo abrir y detener la demo",
               "GitHub guarda el proyecto privado del equipo. Cada integrante puede abrir su propia computadora temporal en el navegador. GitHub llama Codespace a esa sesión.")
    y = g.paragraph(y, "1. Acepta tu invitación", "Inicia sesión con la cuenta invitada. Si ya puedes ver los archivos del proyecto, pasa al siguiente paso.")
    y = g.url(y-8, REPO+"/invitations")
    y = g.paragraph(y, "2. Abre la sesión del proyecto", "La primera vez elige «Create new codespace». Si ya creaste una sesión en la rama «comite-preventivo», puedes elegir «Resume this codespace».")
    y = g.url(y-8, QUICK)
    y = g.paragraph(y, "3. Busca la pantalla de Chiclayo", "La demo también está dentro del cuaderno que se abre en el editor. Para verla a pantalla completa, abre «Puertos» o «Ports» en el panel inferior y pulsa el globo de la fila 8000. Desde el README se puede leer la prueba completa sin iniciar una sesión.")
    y = g.paragraph(y, "4. Detén el Codespace al terminar", "Abre la lista de tus sesiones, pulsa los tres puntos junto al nombre de Vigía y elige «Stop codespace». Cerrar la pestaña puede dejar la sesión encendida hasta su suspensión automática.")
    y = g.url(y-8, OFF)
    y = g.callout(y, "Cuánto consume una prueba", "GitHub Free personal incluye al mes 120 horas-núcleo y 15 GB-mes de almacenamiento. Diez minutos de uso en una máquina de dos núcleos consumen 20 minutos-núcleo. Dentro de tu saldo la prueba es gratuita. Al detenerla, cesa el cómputo y el almacenamiento sigue contando.")
    g.finish(g.link(y, "Consultar las condiciones de uso de Codespaces", BILL))

    y = g.page("Comparación de Chiclayo", "Qué hace cambiar el mercado elegido",
               "El Modelo reúne ocho créditos por S/ 150 000 y José Balta siete por S/ 130 000. Cada método puede escoger una medida. Los tres usan la misma cartera de ejemplo, documentos y horas.")
    y = g.table(y, [144,121,122,WIDTH-387],
                ["Condición en Balta", "Excel por saldo", "Excel completo", "Vigía"],
                [["Sin aporte ni ficha", "Modelo", "Reservar", "Reservar"],
                 ["Aporte firmado, falta ficha", "Modelo", "Reservar", "Reservar"],
                 ["Aporte y ficha, 24 h", "Modelo", "José Balta", "José Balta"],
                 ["Aporte y ficha, 23 h", "Modelo", "Reservar", "Reservar"]])
    y = g.paragraph(y, "Qué lee cada columna", "Excel por saldo elige el mercado viable donde la Caja tiene más dinero prestado. Excel completo y Vigía comparan la pérdida crediticia evitada con el gasto de la Caja. Reservan el presupuesto si ninguna medida viable deja un beneficio positivo. La práctica actual de Caja Trujillo queda por confirmar.")
    y = g.paragraph(y, "Qué acredita cada documento", "La carta indica cuánto cubriría el proveedor y sus condiciones. La ficha técnica confirma el acceso y la posibilidad de instalar la barrera. En el ensayo, la barrera requiere 24 horas. Si queda una hora menos, el aporte sigue vigente y la instalación queda fuera de plazo.")
    y = g.callout(y, "Qué mirar antes de revelar el desenlace", "Elige una medida o reserva, y anota por qué. Después abre el reporte del 3 de abril. Un comerciante del Modelo informó de 32 puestos inundados en su sector. Esa noticia cuenta lo que pasó después e impide atribuirle a la demo un ahorro observado.")
    g.finish(g.link(y, "Revisar el aviso, los mapas diarios y el reporte posterior", DOCS+"fuentes/Aviso_103_Chiclayo.md"))

    y = g.page("Lectura financiera", "Cómo leer la decisión en soles",
               "El saldo de cartera es el monto de préstamos pendientes. La pérdida esperada es lo que la Caja estima dejar de recuperar, en promedio, durante los siguientes doce meses.")
    y = g.table(y, [147,110,105,WIDTH-362],
                ["Decisión", "Pérdida de crédito", "Gasto de la Caja", "Pérdida más gasto"],
                [["Reservar", "S/ 9 320", "S/ 0", "S/ 9 320"],
                 ["Estantes en el Modelo", "S/ 8 495", "S/ 900", "S/ 9 395"],
                 ["Barrera cofinanciada en Balta", "S/ 8 540", "S/ 300", "S/ 8 840"]])
    y = g.paragraph(y, "Cuándo convendrían los estantes", "Los estantes evitan S/ 825 de pérdida esperada y cuestan S/ 900. Con estos supuestos, una cotización por debajo de S/ 825 o un aporte superior a S/ 75 cambiaría el resultado financiero. Los comerciantes conservarían en promedio S/ 3 500 de inventario si la medida se ejecuta.")
    y = g.paragraph(y, "Por qué la barrera puede convenir", "La barrera cuesta S/ 1 400. El proveedor del ejemplo cubre S/ 1 100 y la Caja paga S/ 300. Si se verifican la instalación y el plazo, evitar S/ 780 de pérdida dejaría S/ 480 netos al banco. La mercadería conservada valdría S/ 2 812,50 en promedio.")
    y = g.callout(y, "Cómo reproducirlo en Excel", "Abre «Decisión» para comparar los planes. En «Supuestos» prueba 23 horas o cambia el aporte. En «Cálculo» revisa qué medida queda fuera y por qué. El 25 % de riesgo de inundación local en siete días es un supuesto editable. Ambos puntos figuran en el polígono de nivel 1 del aviso.")
    y = g.paragraph(y, "Dónde interviene hoy el modelo", "Una regresión ajustada a datos sintéticos relaciona la cantidad de mercadería perdida y los días sin vender con el riesgo de impago. Las reglas financieras convierten ese cambio en soles. Habría que comprobar con datos reales si predice mejor que una regla sencilla.")
    g.finish(g.link(y, "Abrir el Excel editable de Chiclayo", DOCS+"Comparacion_Chiclayo.xlsx"))

    y = g.page("Simulador general", "Cómo explorar tres mercados",
               "Desde la comparación pulsa «Abrir el simulador general». En esta segunda vista el comité tiene 48 horas, puede elegir más de una medida y comparar Virú con los dos mercados de Chiclayo.")
    y = g.image(y, HERE/"mesa.png", 267)
    y = g.paragraph(y, "Cambia un supuesto a la vez", "Con «Solo prevención» el plan elige el almacén en Virú y deja S/ 150 netos. Con «Más compras» se eligen los estantes del Modelo y el resultado sube a S/ 525. Un pedido adicional solo da margen al banco si efectivamente financia parte de la compra.")
    y = g.paragraph(y, "Explora el mapa y las cuentas", "Elige una sede y una medida para ver su precio, el aporte y las horas necesarias. Los puntos representan clientes ficticios. Al activar «Ambos efectos», los estantes y la barrera caben en el presupuesto y darían S/ 1 005 netos en el escenario. «Restablecer» devuelve los supuestos iniciales.")
    g.finish(g.link(y, "Ver los escenarios completos, sus fórmulas y los límites de la proyección", DOCS+"Escenarios_de_campana.md"))

    y = g.page("Medidas preventivas", "Qué se compraría en cada mercado",
               "Una agencia tendría que confirmar disponibilidad, capacidad, precio y condiciones con la asociación o el proveedor. Estas imágenes ilustran las medidas propuestas.")
    y = g.photo(y, "almacen.jpg", "Virú · Almacén y traslado", "Reservar un local seco para mover lotes antes de la lluvia. Comprobar cuántos caben, tiempo de flete, custodia y forma de devolverlos. El ejemplo de campaña supone 12 horas.")
    y = g.photo(y, "estantes.jpg", "Modelo · Estantes elevados", "Elevar existencias que podrían mojarse. Contrastar altura del agua, estabilidad de los soportes e inventario que cabe. El expediente ficticio contempla seis horas de instalación.")
    y = g.photo(y, "barrera.jpg", "José Balta · Barrera desmontable", "Proteger un acceso identificado. Una persona competente debe revisar drenaje, vías de evacuación, permisos y tiempo real de montaje. El expediente supone 24 horas.")
    y = g.callout(y, "A quién alcanzaría", "Los 15 créditos de Chiclayo ya están incluidos en los 30 del simulador general. En 2016 INEI contó 1 541 puestos en funcionamiento en los tres mercados. Una agencia necesitaría actualizar los padrones y verificar qué puestos podrían participar antes de estimar la cobertura real.")
    g.finish(g.link(y, "Ver el protocolo de las medidas y los supuestos", REPO+"/blob/main/demo_viru/protocolo.md"))

    y = g.page("Prueba para el jurado", "Qué falta demostrar en la presencial",
               "Con datos precargados, una hoja completa de Excel y la aplicación llegan a las mismas cuatro decisiones. El siguiente paso es medir qué sucede cuando llega información nueva y alguien debe revisarla.")
    y = g.workflow(y, [("SENAMHI", "Emite o actualiza el aviso."), ("Agencia y mercado", "Verifican aporte y plazo."), ("Riesgos", "Compara y deriva la medida.")])
    y = g.paragraph(y, "Primer día · Del aviso al expediente", "Importar un aviso nuevo y una tabla con zona, número de créditos y saldo. Registrar fecha, vigencia y versión. Comprobar que una actualización modifica el episodio correspondiente y deja visible qué dato requiere cotejo.")
    y = g.paragraph(y, "Segundo día · De la cotización a la decisión", "Cargar una carta nueva. Un lector asistido por un modelo de lenguaje podría proponer importe, vigencia y cita. La agencia coteja el documento. Las reglas comprueban presupuesto, ficha y plazo. Riesgos derivaría la recomendación a quien corresponda según el procedimiento que valide la Caja.")
    y = g.paragraph(y, "Cómo medir si vale la pena", "Dos revisores resolverían expedientes equivalentes alternando Excel completo y Vigía. Registraríamos minutos hasta la decisión documentada, aciertos sobre el total y aprobaciones improcedentes sobre los casos de control. Una meta es que ninguna oferta vencida o técnicamente inviable llegue a aprobarse.")
    y = g.callout(y, "Qué comprobaría un piloto real", "Contrastar el daño al inventario y el tiempo hasta reabrir. Seguir la recuperación de créditos y comparar grupos expuestos similares. Para medir si proteger un mercado atrae inversión, distinguir la intención de compra del pedido pagado y del desembolso del proveedor.")
    y = g.link(y, "Concepto completo para el formulario", DOCS+"Concepto_24.md")
    y = g.link(y, "Ver las cuatro decisiones desde GitHub sin abrir Codespaces", DOCS+"Prueba_Chiclayo.md")
    y = g.link(y, "Qué evidencia necesita el equipo para llegar a la final", DOCS+"Preparar_la_final.md")
    g.finish(g.link(y, "Descargar la hoja de campaña y registrar los supuestos", DOCS+"Viru_piloto_48h.xlsx"))
    g.c.save()



def make_docx():
    from docx import Document
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.shared import Inches, Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    source = HERE / "Concepto_24.md"
    doc = Document()
    section = doc.sections[0]
    section.left_margin, section.right_margin = Inches(.92), Inches(.9)
    section.top_margin, section.bottom_margin = Inches(.76), Inches(.73)
    for name, size, color in (("Normal",11,"241D1D"),("Title",25,"000000"),("Heading 1",16,"000000"),("Heading 2",14,"000000"),("Heading 3",12,"000000")):
        style = doc.styles[name]
        style.font.name = FONT_LABEL
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_after = Pt(6)
    for props in [doc.styles[s]._element.get_or_add_rPr() for s in ("Title", "Heading 1", "Heading 2", "Heading 3")]:
        color = props.find(qn("w:color"))
        for attribute in ("themeColor", "themeTint", "themeShade"):
            color.attrib.pop(qn("w:" + attribute), None)
    title_props = doc.styles["Title"]._element.get_or_add_pPr()
    border = title_props.find(qn("w:pBdr"))
    if border is not None:
        title_props.remove(border)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.12
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(12)
    header = section.header.paragraphs[0]
    header.paragraph_format.space_after = Pt(4)
    band = OxmlElement("w:pBdr")
    rule = OxmlElement("w:bottom")
    for attr, value in {"val": "single", "sz": "20", "color": RED[1:], "space": "5"}.items():
        rule.set(qn("w:"+attr), value)
    band.append(rule)
    header._p.get_or_add_pPr().append(band)
    head=header.add_run("VIGÍA    /    PROPUESTA DEL EQUIPO    /    CAJATHÓN 2026")
    head.font.size=Pt(9)
    head.bold=True
    head.font.color.rgb=RGBColor.from_string("000000")
    foot=section.footer.paragraphs[0]
    foot.paragraph_format.tab_stops.add_tab_stop(Inches(6.62), WD_TAB_ALIGNMENT.RIGHT)
    foot.add_run("RIE-01    /    Microfinanzas resilientes al clima\t").font.size=Pt(9)
    field=OxmlElement("w:fldSimple")
    field.set(qn("w:instr"),"PAGE")
    foot._p.append(field)
    doc.core_properties.title="Vigía | Concepto de solución para el comité de riesgos"
    doc.core_properties.author="Equipo Vigía"
    tab = None
    for line in source.read_text(encoding="utf-8-sig").splitlines():
        line=line.strip()
        if not line or line.startswith("<!--") or line == "---":
            tab = None
            continue
        if line.startswith("|"):
            fields=[s.strip() for s in line.strip("|").split("|")]
            if fields[0].strip(":").startswith("---"):
                continue
            is_head = tab is None
            if is_head:
                tab=doc.add_table(rows=0, cols=len(fields))
                tab.autofit=False
                widths = (1.08, 1.52, 2.34, .91, .89) if len(fields)==5 else (2.08,1.76,1.46,1.44)
                for col,width in zip(tab.columns,widths):
                    col.width=Inches(width)
            row=tab.add_row()
            for cell,field,width in zip(row.cells,fields,widths):
                cell.width=Inches(width)
                p=cell.paragraphs[0]
                p.paragraph_format.space_after=Pt(4)
                p.paragraph_format.space_before=Pt(4)
                r=p.add_run(field.replace("**",""))
                r.font.size=Pt(9)
                r.bold=is_head or "**" in field
                r.font.color.rgb=RGBColor.from_string("FFFFFF" if is_head else INK[1:])
                sh=OxmlElement("w:shd")
                sh.set(qn("w:fill"),DEEP[1:] if is_head else ("F7F5F4" if len(tab.rows)%2==0 else "FFFFFF"))
                cell._tc.get_or_add_tcPr().append(sh)
            continue
        tab = None
        depth=len(line)-len(line.lstrip("#"))
        if depth and line[depth:depth+1]==" ":
            p=doc.add_paragraph(style="Title" if depth==1 else "Heading " + str(depth-1))
            if line in ("## Enfoque tecnológico", "## Nivel de desarrollo esperado"):
                p.paragraph_format.page_break_before=True
            line=line[depth:].strip()
        elif line.startswith(("- ","* ")):
            p=doc.add_paragraph(style="List Bullet")
            line=line[2:]
        else:
            p=doc.add_paragraph()
        if line.startswith("**Cajathón 2026"):
            shade=OxmlElement("w:shd")
            shade.set(qn("w:fill"),YELLOW[1:])
            p._p.get_or_add_pPr().append(shade)
        for part in re.split(r"(\*\*.+?\*\*|\[.+?\]\([^\)]+\))",line):
            linked=re.fullmatch(r"\[(.+?)\]\(([^\)]+)\)",part)
            if linked:
                from docx.opc.constants import RELATIONSHIP_TYPE as RT
                h=OxmlElement("w:hyperlink")
                from urllib.parse import urljoin
                target=urljoin(REPO+"/blob/main/docs/", linked[2])
                h.set(qn("r:id"),doc.part.relate_to(target, RT.HYPERLINK, is_external=True))
                run=OxmlElement("w:r"); prop=OxmlElement("w:rPr"); clr=OxmlElement("w:color")
                clr.set(qn("w:val"),DEEP[1:]); prop.append(clr)
                underline=OxmlElement("w:u")
                underline.set(qn("w:val"),"single"); prop.append(underline); run.append(prop)
                tx=OxmlElement("w:t"); tx.text=linked[1]; run.append(tx); h.append(run); p._p.append(h)
            else:
                r=p.add_run(part[2:-2] if part.startswith("**") else part)
                if part.startswith("**"):
                    r.bold=True
    doc.save(HERE/"Concepto_Viru_RIE01.docx")


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solo", choices=["pdf","docx"])
    args=parser.parse_args()
    if args.solo!="docx":
        make_pdf()
    if args.solo!="pdf":
        make_docx()
