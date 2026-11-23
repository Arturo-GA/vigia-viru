"""Construye el concepto Word y los originales HTML para imprimir los dos PDF."""
import argparse
import html
import re
from pathlib import Path
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Cm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = "https://github.com/Arturo-GA/vigia-viru"
BLOB = REPO + "/blob/main/docs/"
DEMO = "https://codespaces.new/Arturo-GA/vigia-viru/tree/reserva-chiclayo?quickstart=1"
OFF = "https://github.com/codespaces"
QUOTA = "https://docs.github.com/en/billing/concepts/product-billing/github-codespaces"
AVISO = "https://www.gob.pe/institucion/senamhi/informes-publicaciones/6709709-aviso-meteorologico-n-103-2025-dz2"
RPP = "https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048"
PROV = "https://palletsstandard.com.pe/cotizacion/"


def link(text, dest):
    return '<a href="' + html.escape(dest, quote=True) + '">' + html.escape(text) + '</a>'


def par(s):
    return '<p>' + s + '</p>'


def item(t, s):
    return '<article><h3>' + t + '</h3>' + par(s) + '</article>'


def note(s):
    return '<aside>' + s + '</aside>'


def table(headings, rows):
    return '<table><thead><tr>' + ''.join('<th>'+h+'</th>' for h in headings) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows) + '</tbody></table>'


def print_files(dest):
    font = (ROOT/"demo_viru/dist/media/roboto-latin.woff2").as_uri()
    css = """@page{size:A4;margin:0}*{box-sizing:border-box}@font-face{font-family:Roboto;src:url(FUENTE);font-weight:400 900}body{font:12pt/1.45 Roboto,Arial,sans-serif;color:#241d1d;margin:0}section{height:297mm;padding:14mm 16mm 18mm;break-after:page;border-top:5px solid #ff0901;position:relative}section:last-child{break-after:auto}header{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #ddd4d4;padding-bottom:9px}header b{font-size:22pt;color:#a31e18;letter-spacing:-1px}header span,footer{font-size:10pt;color:#615655}h1{font-size:28pt;letter-spacing:-1.5px;line-height:1.03;margin:8mm 0 4mm}h3{font-size:14pt;line-height:1.1;margin:4.5mm 0 1.5mm}p{margin:2mm 0 3mm}aside{background:#fff2c8;border-left:4px solid #ffc200;padding:3mm 4mm;margin:4mm 0}table{border-collapse:collapse;width:100%;margin:4mm 0;font-size:11pt}td,th{padding:2.3mm;border-bottom:1px solid #dfdada;text-align:left}th{background:#8b211c;color:white}img{max-width:100%;display:block}a{color:#971f18;overflow-wrap:anywhere}footer{position:absolute;bottom:9mm;left:16mm;right:16mm;display:flex;justify-content:space-between;border-top:1px solid #ddd4d4;padding-top:3mm}.mini{font-size:10pt}.screen{height:148mm;margin:2mm auto;object-fit:contain}""".replace("FUENTE",font)
    def out(name,kind, pages):
        content = "".join('<section><header><b>Vigía</b><span>'+kind+' · Chiclayo</span></header><h1>'+title+'</h1>'+body+'<footer><span>Prevención compartida · Equipo Cajathón</span><span>'+str(i)+' / '+str(len(pages))+'</span></footer></section>' for i,(title,body) in enumerate(pages,1))
        (dest/(name+".html")).write_text('<!doctype html><html lang="es"><meta charset="utf-8"><title>'+kind+' · Vigía</title><style>'+css+'</style><body>'+content+'</body></html>',encoding="utf-8")
    tests=table(["Condición del ejercicio","Qué debe aparecer"],[
        ["Inicio · ocho puestos, sin aporte extra","Faltan S/20. Cero jabas con plan viable."],
        ["Agregar S/20 de la asociación","Listo para evaluación. 24 jabas, ocho puestos y S/60 que se pedirían a la Caja."],
        ["Mantener el aporte y bajar el cupo a 12","Cuatro puestos con espacio. Faltan S/80 sobre el tope. Cero jabas con plan viable."],
        ["Restituir 24 y marcar que el camión ya salió","Se cierra la opción de traslado. Cero jabas con plan viable."],
        ["El proveedor solo promete cotizar","Falta confirmar la entrega. Cero jabas con plan viable."]])
    out("Guia_Vigia_Viru","Guía de uso",[
        ("Qué estás probando",par("Ocho puestos de verduras del Mercado Modelo de Chiclayo comparten el costo de un traslado a un almacén seco. En la mesa puedes comprobar si la Caja tendría una opción que evaluar antes de la lluvia.")+
         '<img class="screen" src="'+(HERE/"Reserva_Chiclayo.png").as_uri()+'" alt="Pantalla inicial de la demo">'+
         note("Empieza en <b>Faltan S/20</b>. Busca «Aporte adicional de la asociación» y elige «S/20 confirmados». Deja el camión disponible y el cupo en 24 jabas.")+
         par(link("Abrir la demo privada en Codespaces",DEMO))),
        ("Cómo leer la decisión",par("El aviso meteorológico y el mercado son reales. Las cantidades de esta mesa sirven para practicar.")+
         item("Jaba, cupo y plan viable","Una jaba es una caja para transportar verduras. Cada puesto necesita tres. El cupo es el espacio disponible. Un plan cuenta como viable cuando tiene espacio, transporte confirmado a tiempo y fondos suficientes.")+
         item("Aportes y respaldo","La oferta completa cuesta S/240. Ocho puestos con cupo aportan S/20 cada uno. Quedan S/80 por cubrir y el tope simulado de la Caja es S/60. De ahí salen los S/20 que faltan inicialmente.")+tests+
         note("«Listo para evaluación» deja la autorización en manos del comité. Para verificar la recepción física hay que contar las jabas entregadas a tiempo y medir su estado.")),
        ("Cómo entrar y salir",item("1. Acepta el acceso al repositorio",link(REPO+"/invitations",REPO+"/invitations")+" con la cuenta invitada.")+
         item("2. Abre tu propia demo",link(DEMO,DEMO)+". La primera vez pulsa <b>Create a new codespace</b>. Usa <b>Resume this codespace</b> si ya creaste uno en la rama reserva-chiclayo. Si aparece el editor, abre <b>Puertos / Ports → 8000 → globo</b>.")+
         item("3. Al terminar, detén el entorno",link(OFF,OFF)+" → <b>⋯ → Stop codespace</b>. Al detenerlo, cesa el cómputo. El almacenamiento se mantiene mientras exista el entorno.")+
         note("GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes por mes. Diez minutos en una máquina de dos núcleos consumen 20 minutos-núcleo. La prueba entra en la cuota incluida si tienes saldo. "+link("Condiciones de GitHub",QUOTA))+
         item("Evidencia y prueba de IA","En «Aviso y evidencia» encontrarás el aviso y el reporte del mercado. La mesa usa condiciones precargadas. En la presencial, la IA deberá leer ofertas nuevas con citas y superar una comparación con analistas usando los mismos documentos, presupuesto y tiempo.")+
         par(link("PDF del proyecto",BLOB+"Defensa_Vigia.pdf")+" · "+link("Concepto del 24",BLOB+"Concepto_24.md")+" · "+link("Mismo caso en Excel",BLOB+"Reserva_Chiclayo.xlsx")))])
    out("Defensa_Vigia","Proyecto para RIE-01",[
        ("Qué decide la Caja",par("Vigía ayuda a evaluar el respaldo que falta para mover mercadería de varios puestos antes de una lluvia. El comité ve quién tiene cupo, cuándo vence el traslado, cuánto piden los participantes y qué condiciones deben confirmarse.")+
         item("Por qué Chiclayo","SENAMHI emitió el aviso 103 el 1 de abril de 2025. El cruce con los puntos de los mercados Modelo y José Balta indicó nivel 1 el 3 y 4 de abril. El día 3, RPP documentó agua en el sector de verduras del Modelo. Un comerciante estimó unos 32 puestos afectados. Se desconoce cuánto perdieron y cuáles eran clientes de la Caja.")+
         par(link("Aviso de SENAMHI",AVISO)+" · "+link("Reporte de RPP",RPP))+
         table(["Quién","Acción antes de comprometer fondos"],[["Puesto","Confirma jabas y aporte. Participa si tiene espacio."],["Asociación","Reúne las confirmaciones y el aporte colectivo adicional."],["Proveedor","Confirma espacio seco, salida, precio total y condiciones."],["Comité de la Caja","Revisa el faltante dentro de sus facultades y decide si respalda el traslado."],["Operador","Después de la salida, registra jabas recibidas, tiempo y daños."]])+
         note("El apoyo y su modalidad son hipótesis del equipo. Un piloto requiere un responsable autorizado en la Caja y un operador que pueda ejecutar el traslado.")),
        ("Qué demuestra la mesa",par("El caso precargado permite recorrer las decisiones sin pedir una cartera bancaria. Los ocho puestos, la oferta de S/240, el tope de S/60 y los recursos logísticos son simulados.")+tests+
         item("Qué ganaría el comerciante","Si la medida funciona, podría conservar inventario vendible. Un piloto mediría valor y margen preservados después del traslado, almacenamiento y merma, comparando puestos en condiciones similares.")+
         item("Qué ganaría la Caja","Si el apoyo definitivo cuesta S/60 sobre S/60.000 de cartera vinculada, la pérdida esperada debe reducirse en más de 0,10 % del saldo para cubrir el aporte, además de gastos operativos. Si fuera un préstamo recuperable, se usaría su costo esperado neto. La prueba actual no establece una ganancia.")+
         par(link("Abrir la mesa interactiva",DEMO))),
        ("Qué construiremos en la presencial",item("Día 1 · Leer ofertas con evidencia","Un modelo de lenguaje propondrá precio, cupo, condiciones y hora límite y citará el fragmento correspondiente. Un proveedor real de Lambayeque promete responder una solicitud de cotización en menos de 24 horas. Esa publicación requiere una segunda confirmación para contar con una entrega. "+link("Ver la fuente",PROV))+
         item("Día 2 · Verificar la decisión bajo cambios","Recibir confirmaciones individuales, guardar versiones fechadas y probar documentos reservados. Comparar la mesa con una buena plantilla y analistas con los mismos insumos, dinero y tiempo. Contar jabas con plan viable, puestos únicos, errores y costo de revisión.")+
         item("Qué exigir para escalar","Primero validar participación, operador, permisos, esfuerzo y beneficio en un mercado. En otro mercado se reutiliza el cálculo y se verifican sus propios costos, plazos y recursos. La inversión futura y la confianza requieren seguimiento en campañas sucesivas.")+
         item("Qué descartamos","Con 15.357 créditos históricos de una entidad peruana anonimizada, el método de selección con menos exposición a mora cambió en cada una de tres campañas. El clima regional y la mora observada no identifican capital salvado en Caja Trujillo. "+link("Comparación por campaña",REPO+"/tree/main/evidencia/multicampana"))+
         note(link("Concepto completo",BLOB+"Concepto_24.md")+" · "+link("Guía para probar la aplicación",BLOB+"Guia_Vigia_Viru.pdf")))])


def doc_link(paragraph, label, target):
    if not target.startswith("http"):
        target = REPO + "/blob/main/" + (HERE / target).resolve().relative_to(ROOT).as_posix()
    rid = paragraph.part.relate_to(target, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    run, props, color = OxmlElement("w:r"), OxmlElement("w:rPr"), OxmlElement("w:color")
    color.set(qn("w:val"), "AA1E18")
    props.append(color); run.append(props)
    text = OxmlElement("w:t"); text.text = label
    run.append(text); h.append(run); paragraph._p.append(h)


def word():
    d = Document()
    sec = d.sections[0]; sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(2.0)
    sec.left_margin = sec.right_margin = Cm(2.25)
    sec.header.paragraphs[0].text = "VIGÍA     /     RIE-01     /     CHICLAYO"
    sec.footer.paragraphs[0].text = "Cajathón     ·     Equipo Vigía     ·     Concepto de solución"
    d.core_properties.title = "Vigía | Prevención compartida para mercados"
    style = d.styles["Normal"]; style.font.name = "Arial"; style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(7)
    for name, color in [("Title","241D1D"),("Heading 1","AA1E18")]:
        heading = d.styles[name]
        heading.font.name = "Arial"
        heading.font.color.rgb = RGBColor.from_string(color)
        props = heading.element.get_or_add_pPr()
        border = props.find(qn("w:pBdr"))
        if border is not None:
            props.remove(border)
    header_run = sec.header.paragraphs[0].runs[0]
    header_run.bold = True
    header_run.font.name = "Arial"
    header_run.font.color.rgb = RGBColor.from_string("AA1E18")
    for line in (HERE / "Concepto_24.md").read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        if line.startswith("# "): d.add_paragraph(line[2:], style="Title"); continue
        if line.startswith("## "): d.add_heading(line[3:], level=1); continue
        p = d.add_paragraph()
        if line.startswith("- "): line = "• " + line[2:]
        for token in re.split(r"(\*\*.+?\*\*|\[[^\]]+\]\([^)]+\)|https?://\S+)", line):
            if token.startswith("**") and token.endswith("**"): p.add_run(token[2:-2]).bold = True
            elif token.startswith("[") and "](" in token:
                label, url = token[1:-1].split("](",1); doc_link(p,label,url)
            elif token.startswith("http"): doc_link(p,token,token)
            else: p.add_run(token)
    d.save(HERE / "Concepto_Viru_RIE01.docx")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("temporales",type=Path)
    dest=parser.parse_args().temporales.resolve()
    dest.mkdir(parents=True,exist_ok=True)
    word()
    print_files(dest)
