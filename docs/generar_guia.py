"""Regenera la guía PDF y la ficha Word. Dependencias: reportlab, pillow, python-docx."""
from pathlib import Path
import re
import reportlab
from PIL import Image, ImageOps
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
MEDIA = HERE.parent / "demo_viru" / "dist" / "media"
QUICK = "https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1"
REPO = "https://github.com/Arturo-GA/vigia-viru"
OFF = "https://github.com/codespaces"
BILL = "https://docs.github.com/en/billing/concepts/product-billing/github-codespaces"
INEI = "https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf"
CEN = "https://sigrid.cenepred.gob.pe/sigridv3/documento/4101"
PRODUCE = "https://pndp.produce.gob.pe/noticias/produce-destina-s-4-millones-para-proteger-87-mercados-de-abastos-del-norte-frente-al-fenomeno-el-nino/"
ENFEN = "https://enfen.imarpe.gob.pe/"
W, H = A4
X, WIDTH = 40, W - 80
GREEN, INK, MUTED, LIGHT, PALE, GOLD = "#114F45", "#172D2A", "#455F58", "#DBE7E0", "#EEF5EE", "#DDF099"
FONTDIR = Path(reportlab.__file__).parent / "fonts"
for family, filename in (("Vigia", "Vera.ttf"), ("VigiaBold", "VeraBd.ttf")):
    pdfmetrics.registerFont(TTFont(family, str(FONTDIR / filename)))


class Guide:
    def __init__(self):
        self.c = Canvas(str(HERE / "Guia_Vigia_Viru.pdf"), pagesize=A4)
        self.c.setTitle("Vigía Virú | Decidir dónde invertir antes de una inundación")
        self.c.setAuthor("Equipo Vigía Virú | Cajathón 2026")
        self.number = 0

    def rect(self, x, top, w, h, color, radius=0):
        self.c.setFillColor(colors.HexColor(color))
        self.c.roundRect(x, H - top - h, w, h, radius, fill=1, stroke=0)

    def txt(self, x, top, msg, size=10, bold=False, color=INK):
        self.c.setFillColor(colors.HexColor(color))
        self.c.setFont("VigiaBold" if bold else "Vigia", size)
        self.c.drawString(x, H - top - size, msg)

    def para(self, top, msg, x=X, width=WIDTH, size=10.4, leading=15.6, bold=False, color=INK):
        family = "VigiaBold" if bold else "Vigia"
        lines = simpleSplit(msg, family, size, width)
        for t in lines:
            self.txt(x, top, t, size, bold, color)
            top += leading
        return top

    def start(self, section, title, desc):
        self.number += 1
        self.rect(0, 0, W, 9, GREEN)
        self.txt(X, 33, "VIGÍA VIRÚ  /  COMITÉ DE PREVENCIÓN", 9, True, GREEN)
        self.txt(X, 69, section.upper(), 9, True, MUTED)
        y = self.para(90, title, size=24.5, bold=True, leading=32, color=INK)
        return self.para(y + 9, desc, size=11.1, leading=17, color=MUTED) + 23

    def end(self):
        self.rect(X, 790, WIDTH, 1, LIGHT)
        self.txt(X, 804, "CAJATHÓN   /   RIE-01    •    GUÍA DEL EQUIPO", 8, True, MUTED)
        self.txt(W - 76, 804, f"{self.number:02d}  /  06", 8, True, MUTED)
        self.c.showPage()

    def sub(self, y, title):
        self.txt(X, y, title, 13.3, True, GREEN)
        return y + 23

    def paragraph(self, y, title, body):
        return self.para(self.sub(y, title), body) + 15

    def step(self, y, number, title, msg):
        self.rect(X, y, 26, 26, PALE, 6)
        self.txt(X + 8, y + 4, str(number), 11.5, True, GREEN)
        self.txt(X + 38, y, title, 11.1, True, INK)
        return self.para(y + 18, msg, x=X + 38, width=WIDTH-40, size=10.3, leading=15) + 17

    def box(self, y, title, body):
        lines = simpleSplit(body, "Vigia", 10.4, WIDTH-32)
        h = 45 + 15.4*len(lines)
        self.rect(X, y, WIDTH, h, PALE, 8)
        self.txt(X+16, y+12, title, 11.7, True, GREEN)
        self.para(y+34, body, x=X+16, width=WIDTH-32, leading=15.4)
        return y+h+18

    def link(self, y, label, destination, sub=None):
        self.txt(X, y, label, 10.5, True, GREEN)
        self.c.linkURL(destination, (X, H-y-15, W-X, H-y+3), relative=0, thickness=0)
        if sub:
            return self.para(y+17, sub, size=9.7, leading=14.2, color=MUTED)+11
        return y+23

    def photo(self, y, fname, label, body):
        im = Image.open(MEDIA / fname).convert("RGB")
        crop = ImageOps.fit(im, (440, 254), method=Image.Resampling.LANCZOS)
        self.c.drawImage(ImageReader(crop), X, H-y-93, width=161, height=93)
        self.txt(X+178, y+4, label, 12, True, GREEN)
        self.para(y+27, body, x=X+178, width=WIDTH-178, size=10.3, leading=15)
        return y+111

    def row(self, y, vals, widths, header=False):
        self.rect(X, y, WIDTH, 29, GREEN if header else (PALE if int(y)%2 else "#F8FAF7"))
        x = X+9
        for val, w in zip(vals, widths):
            self.txt(x, y+8, val, 9.4, header, "#FFFFFF" if header else INK)
            x += w
        return y+29

    def flow(self, y, items):
        gap = 18
        w = (WIDTH - gap*(len(items)-1))/len(items)
        for i, (name, body) in enumerate(items):
            left = X+i*(w+gap)
            self.rect(left, y, w, 70, GREEN if i==len(items)-1 else PALE, 6)
            color = "#FFFFFF" if i==len(items)-1 else GREEN
            self.txt(left+9, y+11, name, 10.1, True, color)
            self.para(y+28, body, x=left+9, width=w-17, size=8.6, leading=12.5, color=color)
            if i<len(items)-1:
                self.txt(left+w+4, y+22, "›", 16, True, GREEN)

def make_pdf():
    g = Guide()
    y = g.start("01  /  Decisión del comité", "Un presupuesto, cuatro decisiones", "Con S/ 1.200 y 48 horas para actuar, ¿conviene proteger mercadería en Virú, facilitar compras en Chiclayo o compartir el costo con un proveedor? El equipo compara cuatro escenarios sobre la misma cartera.")
    y = g.sub(y, "Qué plan verás con los supuestos iniciales")
    widths = [146, 199, 82, 87]
    y = g.row(y, ["Escenario", "Medida elegida", "Caja paga", "Neto Caja"], widths, True)
    for row in (["Solo prevención", "Virú · Almacén", "S/ 1.200", "S/ 150"], ["Más compras", "M. Modelo · Estantes", "S/ 900", "S/ 525"], ["Aporte del proveedor", "José Balta · Barrera", "S/ 300", "S/ 480"], ["Ambos efectos", "Estantes + barrera", "S/ 1.200", "S/ 1.005"]):
        y = g.row(y, row, widths)
    y += 20
    y = g.box(y, "Qué significa el resultado", "El neto de la Caja suma pérdida crediticia evitada y margen por financiamiento adicional, y resta el gasto que pagaría la Caja. Cada resultado es un supuesto de simulación. La inversión del proveedor fuera de la medida y la merma evitada a los comerciantes se muestran por separado.")
    y = g.sub(y, "Quién convertiría una simulación en una intervención")
    g.flow(y, [("Asociación", "Identifica lotes, comerciantes y fechas de compra."), ("Agencia y comité", "Verifican evidencia, plazo y presupuesto."), ("Proveedor", "Cotiza, compromete un aporte y ejecuta.")])
    y += 87
    g.para(y, "Si una medida llega tarde, cuesta demasiado o pierde dinero incluso con el apoyo previsto, el comité puede dejar el presupuesto sin gastar. El cuadro evalúa medidas individuales. El costo fijo de una campaña completa se analiza aparte.", size=10.2, color=MUTED)
    g.end()

    y = g.start("02  /  Demo privada", "Cómo probarla en cinco minutos", "Cada compañero usa su cuenta invitada de GitHub y su propio Codespace. Los siguientes enlaces abren la demo y la gestión de ese entorno.")
    y = g.link(y, "1. Aceptar la invitación privada", REPO+"/invitations", "Si ya ves el repositorio, pasa al inicio rápido.")
    y = g.link(y, "2. Abrir el inicio rápido de la aplicación", QUICK, "Pulsa Create codespace o Resume. Si aparece el editor o el README, abre Ports / Puertos y pulsa el globo del puerto privado 8000 para abrir la aplicación. En un entorno antiguo, ejecuta git pull --ff-only en la terminal y recarga.")
    y = g.step(y, 3, "Comparar los cuatro botones", "Deja S/ 1.200 y 48 horas. Cambia entre «Solo prevención», «Más compras», «Aporte del proveedor» y «Ambos efectos». Compara el mercado, el gasto propio y el neto con la tabla de la página 1.")
    y = g.step(y, 4, "Intentar que la recomendación cambie", "En los estantes del Modelo, baja «Compras adicionales» de S/ 24.000 a cero. Vuelve a «Más compras». Al faltar el margen de compras, el almacén de Virú vuelve a ganar. Cambiar de escenario conserva la edición; usa «Restablecer» para recuperar los valores iniciales.")
    y = g.link(y, "5. Detener el Codespace al terminar", OFF, "En tus Codespaces abre «…» y elige Stop codespace. Cerrar solo la pestaña puede dejar el entorno activo hasta su suspensión.")
    y = g.box(y, "Cuánto consume una prueba", "GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes de almacenamiento por mes. Diez minutos con dos núcleos consumen 20 minutos-núcleo. Dentro de la cuota la prueba es gratuita. Stop detiene el cómputo; el entorno conservado sigue usando almacenamiento.")
    g.link(y, "Condiciones de GitHub Codespaces", BILL)
    g.end()

    y = g.start("03  /  Territorio y medidas", "Tres mercados, dos regiones", "El mapa compara 30 clientes ficticios en mercados reales. Los puntos muestran ubicaciones ilustrativas. El número de participantes, el saldo y los tiempos siguientes son supuestos que hay que confirmar en terreno.")
    y = g.photo(y, "almacen.jpg", "Luis Alberto Sánchez  ·  Virú", "Almacén compartido, 12 h de preparación. Se protegerían lotes de 20 comerciantes, incluidos 15 clientes con S/ 180.000 en créditos. Verificar acceso, capacidad, custodia, flete y devolución.")
    y = g.photo(y, "estantes.jpg", "Modelo  ·  Chiclayo", "Estanterías elevadas, 6 h. Escenario con 40 comerciantes, incluidos 8 clientes con S/ 150.000 en créditos. Confirmar qué inventario cabe, si los puestos pueden instalar los estantes y qué pedidos aumentarían.")
    y = g.photo(y, "barrera.jpg", "José Balta  ·  Chiclayo", "Barrera desmontable, 24 h. Escenario con 30 comerciantes, incluidos 7 clientes con S/ 130.000 en créditos. Verificar el aporte del proveedor, el drenaje, los permisos y las rutas de evacuación.")
    y = g.box(y, "Cómo leer el alcance", "INEI contó 107, 910 y 524 puestos en funcionamiento en 2016, en total 1.541 en los tres mercados modelados. Hay 14 candidatos, tres en Virú/Chao y once en Chiclayo. En 13 se identificaron 3.116 puestos históricos. Antes de ampliar, actualizar padrones y verificar beneficiarios únicos.")
    g.para(y, "Campaña: replicar diez veces los estantes del Modelo con S/ 525 netos por mercado y un costo fijo único de S/ 12.000 daría –S/ 6.750. Harían falta 23 mercados equivalentes para cubrir el costo fijo. Cada mercado real requiere cotización y verificación. Imágenes ilustrativas.", size=9.8, color=MUTED)
    g.end()

    y = g.start("04  /  Pérdidas y retorno", "De la inundación al resultado en soles", "La ventana de daño del escenario es de siete días. La pérdida crediticia usa el impago esperado durante doce meses. La Caja y los comerciantes tienen cuentas distintas.")
    y = g.sub(y, "Virú · El caso que explica el ahorro crediticio")
    widths = [270, 117, 127]
    y = g.row(y, ["Concepto", "Sin medida", "Con almacén"], widths, True)
    for row in (["Pérdida crediticia esperada", "S/ 6.300", "S/ 4.950"], ["Gasto de la Caja", "S/ 0", "S/ 1.200"], ["Costo total esperado para la Caja", "S/ 6.300", "S/ 6.150"], ["Pérdida de mercadería esperada", "S/ 4.500", "S/ 2.250"]):
        y = g.row(y, row, widths)
    y += 12
    y = g.para(y, "La exposición es S/ 180.000 y la fracción sin recuperar es 50%. Sin inundación, el impago sería 4%; con inundación, 14% sin medida o 9% con almacén. Con un daño local supuesto en 30%, las tasas medias son 7% y 5,5%. La prevención cuesta S/ 500 de fletes + 400 de custodia + 300 de operación.") + 13
    y = g.paragraph(y, "Modelo · Qué rendimiento dejan las compras", "En estantes se evitarían S/ 825 de pérdida crediticia. S/ 24.000 de compras adicionales × 50% financiado × 12/12 meses de saldo equivalente × 5% de margen neto anual = S/ 600. Restando S/ 900 de costo, el neto de la Caja es S/ 525.")
    y = g.paragraph(y, "José Balta · Cómo reconocer un aporte", "La barrera cuesta S/ 1.400. Un aporte directo hipotético de S/ 1.100 deja S/ 300 a cargo de la Caja. El neto es S/ 780 de pérdida crediticia evitada menos S/ 300 = S/ 480. La inversión externa adicional queda fuera del neto y del descuento de costo.")
    g.para(y, "En la combinación, S/ 525 + S/ 480 = S/ 1.005. El resultado depende de evidencia para los pedidos, el plazo de financiamiento y el aporte. A 20% de riesgo local en Virú, su almacén arroja –S/ 300; su umbral de equilibrio sin otros efectos es 26,67%.", size=9.9, color=MUTED)
    g.end()

    y = g.start("05  /  Modelo y supuestos", "Qué calcula la IA y qué decide la Caja", "Se estima cuánto podría aumentar el impago al perder inventario y días de venta. Las compras futuras, el financiamiento y los aportes se introducen como hipótesis que el equipo puede contrastar.")
    y = g.step(y, 1, "Del daño al impago", "Una regresión aprendida con 1.500 cohortes sintéticas relaciona merma y días de cierre con impago. En 300 cohortes sintéticas de prueba, el error medio absoluto es 1,10 puntos porcentuales, frente a 3,19 al usar el promedio. Falta medir su desempeño en episodios reales.")
    y = g.step(y, 2, "Del impago al plan", "El optimizador compara como máximo una medida por mercado, sujeto a presupuesto y tiempo, además de esperar. Suma el ahorro crediticio y el margen que permita el escenario, luego resta el gasto propio. La contribución al costo está limitada al costo de la medida.")
    y = g.step(y, 3, "Qué escribir en las seis casillas", "«Compras adicionales» es el incremento frente a lo que se compraría de todas formas. «Porcentaje financiado» es la fracción que prestaría la Caja. «Meses de saldo equivalente» aproxima el tiempo que quedaría prestado el capital. «Margen neto anual» se calcula después de costos y riesgo del nuevo financiamiento.")
    y = g.step(y, 4, "Qué pedirle a un proveedor", "«Aporte al costo» es el dinero o servicio valorizado que cubriría parte de la intervención. «Inversión externa adicional» representa inversión inducida fuera de la medida. Solicitar orden, alcance, plazo y responsable de cada uno para evitar doble conteo.")
    g.flow(y+2, [("IA crediticia", "Estima el impago bajo cada daño."), ("Evidencia comercial", "Respalda margen y cofinanciamiento."), ("Comité", "Valida supuestos y autoriza el gasto.")])
    g.end()

    y = g.start("06  /  Prueba en 48 horas", "Qué tiene que demostrar el piloto", "En dos días el equipo puede verificar costos, condiciones y conducta observable. Los pedidos pagados, la merma tras una inundación y el impago se confirman con seguimiento.")
    y = g.step(y, 1, "Día 1 · Recoger la línea de base", "En cada mercado, verificar cotizaciones, capacidad, plazo, permisos y quién pagaría. Usar códigos por comerciante. Registrar pedido anterior, pedido previsto, precio, giro y fecha antes de ofrecer protección.")
    y = g.step(y, 2, "Día 2 · Distinguir intención de compromiso", "Ofrecer plazas y comprobar pedidos aceptados por el proveedor. Comparar el cambio con una lista de espera similar; si los cupos son escasos, sortear entre voluntarios elegibles. Pedir carta o cotización que desglose aporte directo e inversión adicional.")
    y = g.step(y, 3, "Después · Verificar beneficio y escalar", "A 30 días revisar entrega, pago, devoluciones y saldo financiado. A 90 días revisar pagos agregados y a doce meses el impago. Comparar decisiones del modelo frente a alerta distrital y priorización por saldo, bajo igual presupuesto y en un episodio reservado.")
    y = g.box(y, "Mensaje breve para el grupo", "En la demo somos el comité de la Caja. Con S/ 1.200 probemos qué mercado gana al proteger mercadería, financiar compras o conseguir un aporte. Para empezar, acepten la invitación y usen la demo privada de la página 2. Al terminar, abran sus Codespaces y elijan Stop codespace.")
    y = g.sub(y, "Fuentes y hoja del piloto")
    for title, url in (("INEI · Directorio Nacional de Mercados de Abastos 2016", INEI), ("Municipalidad de Chiclayo · Plan propuesto para once mercados", "https://www.gob.pe/institucion/munichiclayo/noticias/1413591-para-aprobacion-elaboran-plan-de-contingencia-y-continuidad-operativa-para-proteger-a-los-mercados-ante-la-ocurrencia-de-el-nino-costero"), ("CENEPRED · Evaluación de inundación en el sector Puente Virú", CEN), ("PRODUCE · Intervenciones públicas preventivas en mercados", PRODUCE), ("ENFEN · Comunicados oficiales sobre El Niño", ENFEN), ("Excel del piloto · Escenarios, registros y prueba en campo", REPO+"/blob/main/docs/Viru_piloto_48h.xlsx")):
        y = g.link(y, title, url)
    g.end()
    g.c.save()



def make_docx():
    from docx import Document
    from docx.shared import Inches, Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    source = HERE / "Concepto_24.md"
    doc = Document()
    section = doc.sections[0]
    section.left_margin, section.right_margin = Inches(.92), Inches(.9)
    section.top_margin, section.bottom_margin = Inches(.76), Inches(.73)
    for name, size, color in (("Normal",10,"233935"),("Title",25,"123E36"),("Heading 1",19,"134F43"),("Heading 2",14,"134F43"),("Heading 3",12,"134F43")):
        style = doc.styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_after = Pt(6)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.05
    doc.styles["Heading 2"].paragraph_format.space_before = Pt(12)
    head=section.header.paragraphs[0].add_run("VIGÍA VIRÚ     /     CAJATHÓN 2026     /     RIE-01")
    head.font.size=Pt(9)
    head.bold=True
    head.font.color.rgb=RGBColor.from_string("397568")
    foot=section.footer.paragraphs[0]
    foot.add_run("Comité de prevención     ·     Concepto de solución                                      ").font.size=Pt(9)
    field=OxmlElement("w:fldSimple")
    field.set(qn("w:instr"),"PAGE")
    foot._p.append(field)
    doc.core_properties.title="Vigía Virú | Concepto de solución para el 24"
    doc.core_properties.author="Equipo Vigía Virú"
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
                r.font.color.rgb=RGBColor.from_string("FFFFFF" if is_head else "233935")
                sh=OxmlElement("w:shd")
                sh.set(qn("w:fill"),"174E44" if is_head else ("EAF1EB" if len(tab.rows)%2==0 else "F8FAF8"))
                cell._tc.get_or_add_tcPr().append(sh)
            continue
        tab = None
        if line in ("## Enfoque tecnológico", "## Nivel de desarrollo esperado", "## Cuatro decisiones que puede probar el jurado", "## Alcance y expansión", "## Fuentes verificables"):
            doc.add_page_break()
        depth=len(line)-len(line.lstrip("#"))
        if depth and line[depth:depth+1]==" ":
            p=doc.add_paragraph(style="Title" if depth==1 else "Heading 2")
            line=line[depth:].strip()
        elif line.startswith(("- ","* ")):
            p=doc.add_paragraph(style="List Bullet")
            line=line[2:]
        else:
            p=doc.add_paragraph()
        for part in re.split(r"(\*\*.+?\*\*|\[.+?\]\([^\)]+\))",line):
            linked=re.fullmatch(r"\[(.+?)\]\(([^\)]+)\)",part)
            if linked:
                from docx.opc.constants import RELATIONSHIP_TYPE as RT
                h=OxmlElement("w:hyperlink")
                from urllib.parse import urljoin
                target=urljoin(REPO+"/blob/main/docs/", linked[2])
                h.set(qn("r:id"),doc.part.relate_to(target, RT.HYPERLINK, is_external=True))
                run=OxmlElement("w:r"); prop=OxmlElement("w:rPr"); clr=OxmlElement("w:color")
                clr.set(qn("w:val"),"14594A"); prop.append(clr); run.append(prop)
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
