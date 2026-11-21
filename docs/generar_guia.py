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
    g=Guide()
    y=g.start("01  /  La decisión", "¿En qué mercado conviene invertir?", "Antes de una inundación, Riesgos tiene un presupuesto y varias formas de proteger a sus clientes. La aplicación ayuda al comité a decidir qué financiar, por cuánto y bajo qué condiciones.")
    y=g.box(y, "Caso de trabajo  ·  Mercado Luis Alberto Sánchez", "Una asociación propone reservar un almacén para trasladar existencias de 20 comerciantes. La Caja financiaría S/ 1.200. Con los supuestos del ejemplo, el gasto reduce en S/ 150 su costo esperado total y evita S/ 2.250 de merma esperada a los comerciantes.")
    y=g.sub(y, "Quién toma cada decisión")
    y=g.step(y,1,"Asociación y comerciantes", "Identifican qué mercadería se podría mover, quién participaría, qué horarios sirven y quién recibe y devuelve los bienes.")
    y=g.step(y,2,"Oficina de Riesgos", "Cruza la exposición de la cartera por mercado con un escenario local de daño. Compara costo, alcance, plazo y pérdida esperada para cada medida.")
    y=g.step(y,3,"Comité de la Caja", "Examina los supuestos, confirma local y cotizaciones, y aprueba, ajusta o descarta el gasto. La simulación conserva la opción de invertir S/ 0.")
    y=g.step(y,4,"Operaciones y asociación", "Si se aprueba, reservan capacidad, documentan traslados y custodia, y dan seguimiento a reapertura, inventario y pagos.")
    g.flow(y+3,[("Comerciante","Confirma el lote y el plazo para moverlo."),("Comité","Compara escenarios y autoriza el gasto."),("Proveedor","Recibe los bienes y registra la devolución.")])
    g.end()
    y=g.start("02  /  Recorrido privado", "Prueba la decisión en cinco minutos", "Cada integrante entra con su cuenta de GitHub. El entorno de Codespaces ejecuta la aplicación dentro del navegador.")
    y=g.link(y,"1. Aceptar la invitación al repositorio", REPO+"/invitations","Si ya puedes ver el repositorio privado, continúa al paso siguiente.")
    y=g.link(y,"2. Abrir el inicio rápido de la demo",QUICK,"Elige Create codespace para crear tu entorno o Resume para volver al tuyo. Espera a que el editor termine de cargar.")
    y=g.paragraph(y,"3. Abrir el puerto 8000","En el panel inferior del editor selecciona Ports / Puertos. Junto al 8000, pulsa el globo «Open in Browser». Aparece la aplicación. Si ves solo el README, sigues en el editor. Si abriste un entorno antiguo, escribe git pull --ff-only en su terminal y recarga la página de la aplicación.")
    y=g.paragraph(y,"4. Probar dos decisiones","Deja S/ 1.200 y 48 horas. En «Explorar mercado» elige Luis Alberto Sánchez. En «Medida a comparar» elige el almacén. Abre «Ver la cuenta y el punto de equilibrio» y baja a 20% la probabilidad local. Observa cómo cambia el plan. Usa «Restablecer» y prueba con solo 6 horas; la preparación del almacén requiere 12.")
    y=g.link(y,"5. Detener el Codespace al terminar",OFF,"En la lista de tus entornos abre «…» y elige Stop codespace. Cerrar la pestaña puede dejar el entorno funcionando hasta la suspensión.")
    y=g.box(y,"¿Cuesta dinero esta prueba?", "GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes al mes. Diez minutos en dos núcleos usan 20 minutos-núcleo. Dentro de la cuota la prueba es gratuita. Al detener el entorno se corta el cómputo; el almacenamiento sigue contando mientras lo conserves.")
    g.link(y,"Consultar las condiciones y límites de GitHub Codespaces",BILL)
    g.end()
    y=g.start("03  /  Lectura de la demo", "Del mapa a una medida concreta", "Los puntos representan 30 clientes ficticios repartidos entre tres mercados reales. Su posición ilustra agrupaciones de cartera. Para decidir en campo hay que verificar las ubicaciones y la exposición efectiva.")
    y=g.para(y,"En «Mapa de exposición», cada círculo naranja es un mercado y los puntos verdes son clientes ficticios. Luis Alberto Sánchez tiene 15 clientes simulados, Modelo de Virú 6 y Central de Chao 9. INEI contó respectivamente 107, 130 y 180 puestos en funcionamiento en 2016. El almacén supone 20 participantes, incluidos 15 clientes.",size=10.5)+19
    y=g.photo(y,"almacen.jpg","Reserva de almacén compartido","Se contrata espacio en un local cuya accesibilidad, seguridad y capacidad deben verificarse. La reserva incluye fletes, custodia y operación. Confirmar espacio, ruta, horarios y responsable.")
    y=g.photo(y,"estantes.jpg","Estanterías elevadas  ·  6 h estimadas","Elevar los bienes que quedarían al alcance del agua. Verificar peso, altura útil, compatibilidad de la mercadería y tiempo de instalación por puesto.")
    y=g.photo(y,"barrera.jpg","Barrera desmontable  ·  24 h estimadas","Evaluar una protección temporal para un acceso común. Verificar permisos, drenaje, accesibilidad y rutas de evacuación con el responsable técnico antes de usarla.")
    g.para(y,"Las tres imágenes son ilustraciones generadas. La elección depende de la exposición, el tiempo de ejecución, los permisos y el presupuesto. Ninguna foto acredita una obra contratada o una ubicación inspeccionada.",size=9.6,color=MUTED)
    g.end()
    y=g.start("04  /  Las cuentas", "¿Cuánto perdería la Caja?", "Escenario ilustrativo del almacén en Luis Alberto Sánchez. El daño se plantea para los próximos siete días y el impago se mide en los doce meses siguientes. Todas las cifras monetarias están en soles.")
    y=g.para(y,"Quince clientes × S/ 12.000 de saldo = S/ 180.000 de cartera. Ante un impago la Caja perdería 50% del saldo tras recuperaciones. Suponemos 30% de probabilidad de daño y 4% de impago si el daño no ocurre.")+12
    w=[239,126,150]
    y=g.row(y,["Qué se compara","Sin prevención","Con almacén"],w,True)
    for row in (["Impago si ocurre el daño","14%","9%"],["Impago medio en doce meses","7,0%","5,5%"],["Pérdida crediticia esperada","S/ 6.300","S/ 4.950"],["Gasto de la Caja","S/ 0","S/ 1.200"],["Costo esperado total para la Caja","S/ 6.300","S/ 6.150"],["Merma esperada de comerciantes","S/ 4.500","S/ 2.250"]):
        y=g.row(y,row,w)
    y+=15
    y=g.paragraph(y,"Cómo se obtiene S/ 150 netos","El impago medio sin prevención es 70% × 4% + 30% × 14% = 7%. La pérdida crediticia es S/ 180.000 × 50% × 7% = S/ 6.300. Con almacén baja a S/ 4.950. El ahorro bruto de S/ 1.350 cubre S/ 500 de fletes, S/ 400 de custodia y S/ 300 de operación.")
    y=g.paragraph(y,"Cuándo deja de convenir","Para cubrir S/ 1.200 se necesita una probabilidad de daño de 26,67% con los demás supuestos fijos. Al 20%, el ahorro bruto cae a S/ 900 y el resultado neto a –S/ 300. Al 30%, se requiere reducir el impago condicional en al menos 4,44 puntos porcentuales.")
    g.para(y,"Los 20 comerciantes exponen S/ 30.000. Si hay daño, una merma de 50% o 25% equivale a S/ 15.000 o S/ 7.500. Multiplicando por 30% se obtienen S/ 4.500 o S/ 2.250. Este beneficio pertenece a los comerciantes; se contabiliza por separado.",size=9.7,leading=14.5,color=MUTED)
    g.end()
    y=g.start("05  /  IA y evidencia", "Qué aprende el modelo", "La aplicación enlaza el daño físico del negocio con el riesgo de impago del crédito. Cada cálculo puede repetirse con supuestos distintos antes de comprometer presupuesto.")
    y=g.step(y,1,"Describir la exposición","La asociación valida mercadería y días de cierre por medida. Riesgos aporta, de ser posible, número de clientes, saldo agregado y recuperaciones por mercado y cohorte.")
    y=g.step(y,2,"Estimar el impago","Una regresión ajustada sobre cohortes sintéticas aprende la relación entre fracción del inventario perdida, días de cierre y aumento del impago. En el ejemplo, perder 10 puntos porcentuales más de inventario suma 1,6 puntos de impago; un día de cierre suma 1 punto.")
    y=g.step(y,3,"Comparar las combinaciones","Se evalúa como máximo una medida por mercado, incluida la opción de no invertir. La aplicación elige la combinación factible con mayor ahorro crediticio esperado después del gasto. El comité revisa por separado el beneficio comercial.")
    y=g.step(y,4,"Probar si la IA aporta","La demo entrena con 1.500 cohortes sintéticas y prueba con otras 300. El error medio absoluto de impago es 1,10 puntos frente a 3,19 al usar el promedio. En campo se necesita repetir la prueba con mercados o eventos reales reservados para validación y un presupuesto idéntico.")
    y=g.box(y,"Fuentes y supuestos","INEI acredita mercados y puestos históricos; CENEPRED describe peligro en el área del puente. ENFEN aporta contexto estacional. El 30%, la cartera, la eficacia de los equipos y los costos son supuestos editables. Una alerta estacional no equivale a una probabilidad de inundación por mercado.")
    g.flow(y,[("Daño físico","Merma del inventario y días de cierre."),("Modelo de IA","Estima la probabilidad de impago a 12 meses."),("Presupuesto","Compara el costo de las medidas factibles.")])
    g.end()
    y=g.start("06  /  Validación en 48 horas", "Qué evidencia puede obtener el equipo", "El piloto puede comprobar tiempos, capacidad, precios e intención respaldada por pedidos. La reducción de impagos y el crecimiento del negocio requieren observación posterior.")
    y=g.step(y,1,"Día 1 · Verificar que la medida se puede ejecutar","Consultar a la asociación y a proveedores. Registrar dos cotizaciones cuando sea posible, capacidad, horarios, tiempos de retiro y devolución, comprobantes y permisos. Verificar dónde quedarían los bienes si la ruta se interrumpe.")
    y=g.step(y,2,"Día 2 · Medir compras con evidencia","Pedir a cada voluntario su pedido previsto en soles antes de la oferta. Registrar por separado la orden posterior verificable, precio, fecha y aceptación. Comparar con comerciantes similares con incorporación posterior cuando sea factible y seguro.")
    y=g.step(y,3,"Tras el piloto · Comprobar el efecto","Revisar pedidos pagados y devoluciones, días de cierre, merma documentada, y a doce meses mora e impago por cohorte. Mantener resultados de la Caja y del comerciante en cuentas separadas. Una respuesta de encuesta por sí sola mide intención.")
    y=g.paragraph(y,"Alcance y expansión","Un primer almacén atendería a 20 comerciantes bajo los supuestos de la demo. Diez intervenciones iguales serían 200 plazas y S/ 12.000 de gasto. Verificar participantes únicos, concentración de clientes, capacidad y precios en cada sede. La escala representa capacidad hipotética.")
    y=g.sub(y,"Fuentes y herramientas del equipo")
    for title, url in (("INEI · Censo Nacional de Mercados de Abastos 2016",INEI),("CENEPRED · Peligro en el sector Puente Virú",CEN),("PRODUCE · Programa preventivo para mercados del norte",PRODUCE),("ENFEN · Comunicados oficiales",ENFEN),("Hoja del piloto · Costos, pruebas y observaciones",REPO+"/blob/main/docs/Viru_piloto_48h.xlsx")):
        y=g.link(y,title,url)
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
    for name, size, color in (("Normal",10.5,"233935"),("Title",25,"123E36"),("Heading 1",19,"134F43"),("Heading 2",14,"134F43"),("Heading 3",12,"134F43")):
        style = doc.styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_after = Pt(6)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.1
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
    for line in source.read_text(encoding="utf-8-sig").splitlines():
        line=line.strip()
        if not line or line.startswith("<!--") or line == "---":
            continue
        if line.startswith("|"):
            fields=[s.strip() for s in line.strip("|").split("|")]
            if fields[0] == "Pregunta del jurado" or fields[0].startswith("---"):
                continue
            p=doc.add_paragraph(style="Heading 3")
            p.add_run(fields[0])
            line=fields[1]
        if line in ("## Tecnología preexistente", "## Resumen para un campo único", "## Fuentes para sustentar la presentación"):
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
        for part in re.split(r"(\*\*.+?\*\*|\[.+?\]\(https?://[^\)]+\))",line):
            linked=re.fullmatch(r"\[(.+?)\]\((https?://[^\)]+)\)",part)
            if linked:
                from docx.opc.constants import RELATIONSHIP_TYPE as RT
                h=OxmlElement("w:hyperlink")
                h.set(qn("r:id"),doc.part.relate_to(linked[2], RT.HYPERLINK, is_external=True))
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
