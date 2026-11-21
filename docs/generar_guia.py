"""Genera la guía del equipo con Python y ReportLab. Ejecutar desde cualquier carpeta."""

from pathlib import Path

import reportlab
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


HERE = Path(__file__).resolve().parent
REPO = "https://github.com/Arturo-GA/vigia-viru"
CODE = "https://codespaces.new/Arturo-GA/vigia-viru"
SOURCES = REPO + "/blob/main/prueba_viru/datos/fuentes.csv"
MODEL = REPO + "/blob/main/demo_viru/protocolo.md"
BUDGET = REPO + "/blob/main/docs/Viru_piloto_48h.xlsx"
HISTORY = "https://elcomercio.pe/economia/caja-trujillo-16-000-clientes-han-reprogramado-creditos-422727-noticia/"
PORTS = "https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace"
W, H = A4
X, R = 40, W - 40
BODY = R - X
INK, TEAL, GRAY = "#172E2A", "#145749", "#405954"
PALE, LINE, LIME, WHITE = "#EEF5F1", "#C7D9D3", "#DAEE9F", "#FFFFFF"

font_dir = Path(reportlab.__file__).parent / "fonts"
for name, filename in [("Guide", "Vera.ttf"), ("GuideBold", "VeraBd.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(font_dir / filename)))

pdf = Canvas(str(HERE / "Guia_Vigia_Viru.pdf"), pagesize=A4)
pdf.setTitle("Vigía Virú | Cómo atender a un comerciante antes de que se quede sin mercadería")
pdf.setAuthor("Equipo Vigía Virú · Cajathon RIE-01")
pdf.setSubject("Guía de la demo privada, ensayo de Virú y diseño del piloto en campo")
pdf.setCreator("Equipo Vigía Virú")


def rect(x, top, w, h, fill):
    pdf.setFillColor(colors.HexColor(fill))
    pdf.rect(x, H - top - h, w, h, fill=1, stroke=0)


def line(x1, top1, x2, top2, color=LINE, width=1):
    pdf.setStrokeColor(colors.HexColor(color))
    pdf.setLineWidth(width)
    pdf.line(x1, H - top1, x2, H - top2)


def words(x, top, content, w=BODY, size=10.5, leading=15, bold=False,
          color=INK, max_h=None):
    font = "GuideBold" if bold else "Guide"
    lines = simpleSplit(content, font, size, w)
    height = len(lines) * leading
    if max_h is not None and height > max_h:
        raise ValueError(f"Texto fuera de su bloque ({height} > {max_h}): {content[:70]}")
    pdf.setFillColor(colors.HexColor(color))
    pdf.setFont(font, size)
    for i, value in enumerate(lines):
        pdf.drawString(x, H - top - size - i * leading, value)
    return top + height


def label(x, top, s, color=TEAL):
    return words(x, top, s, R - x, 8.1, 11, True, color, 11)


def link(x, top, title, url):
    w = pdfmetrics.stringWidth(title, "GuideBold", 9)
    words(x, top, title, w + 1, 9, 13, True, TEAL, 13)
    line(x, top + 12, x + w, top + 12, TEAL, 0.5)
    pdf.linkURL(url, (x, H - top - 15, x + w, H - top + 1), relative=0)


def page(n, short, title, intro):
    pdf.bookmarkPage(f"p{n}")
    pdf.addOutlineEntry(short, f"p{n}", level=0)
    rect(0, 0, W, 7, TEAL)
    label(X, 28, "VIGÍA VIRÚ  /  CAJATHON · RIE-01")
    pdf.setFont("Guide", 8.5)
    pdf.drawRightString(R, H - 37, "Guía del equipo   /   Noviembre 2026")
    line(X, 48, R, 48)
    words(X, 64, title, BODY, 23, 29, True, INK, 58)
    words(X, 109, intro, BODY, 11, 16, False, GRAY, 48)
    line(X, 797, R, 797)
    words(X, 806, short, BODY, 8.2, 12, False, GRAY)
    pdf.drawRightString(R, H - 815, f"{n} / 8")


def panel(x, top, w, h, title, body, fill=PALE, size=10.6):
    rect(x, top, w, h, fill)
    end = words(x + 14, top + 12, title, w - 28, 12.5, 17, True)
    words(x + 14, end + 7, body, w - 28, size, 15.3, max_h=top + h - end - 15)


def item(top, title, body, max_h=58):
    end = words(X, top, title, BODY, 12, 16, True, TEAL)
    return words(X, end + 4, body, BODY, 10.4, 15, max_h=max_h)


def table(top, widths, headers, rows, rh=40):
    headings_h = 36
    rect(X, top, BODY, headings_h, TEAL)
    x = X
    for w, name in zip(widths, headers):
        words(x + 8, top + 6, name, w - 16, 9, 12, True, WHITE, headings_h - 8)
        x += w
    top += headings_h
    for i, row in enumerate(rows):
        if i % 2 == 0:
            rect(X, top, BODY, rh, PALE)
        x = X
        for j, (w, v) in enumerate(zip(widths, row)):
            words(x + 8, top + 7, v, w - 16, 9.8, 13.5, j == 0, INK, rh - 10)
            x += w
        line(X, top + rh, R, top + rh)
        top += rh
    return top


def arrow(x, start, end):
    line(x, start, x, end, TEAL, 1.3)
    line(x - 3, end - 4, x, end, TEAL, 1.3)
    line(x + 3, end - 4, x, end, TEAL, 1.3)


page(1, "El problema y la decisión", "¿A quién llama primero el asesor?",
     "Vigía Virú ayuda a una agencia de microfinanzas a decidir qué negocio todavía podría evitar quedarse sin mercadería durante una interrupción del transporte.")
rect(X, 170, BODY, 137, TEAL)
words(X + 18, 184, "UN PEDIDO DE VERDURAS EN VIRÚ", BODY - 36, 9, 13, True, LIME)
words(X + 18, 208, "Queda un día de inventario.", BODY - 36, 20, 26, True, WHITE)
words(X + 18, 247, "El pedido de V19 viene del mercado Palermo, en Trujillo, y el comerciante declara que cruza el puente. Si aún se puede cambiar el despacho, llamar temprano tiene sentido. Otro puesto del mismo distrito podría abastecerse al lado de su local.", BODY - 36, 10.9, 15.4, False, WHITE, 51)
item(329, "Qué cambia para el comerciante", "Recibe una consulta concreta. ¿Salió el pedido? ¿Hasta qué hora se puede modificar? Con esa información decide si adelanta el despacho, compra parte del volumen cerca o mantiene el plan original.")
item(418, "Qué cambia para la agencia de Caja Trujillo", "En una hora caben diez gestiones simuladas. El asesor ve el inventario, la dependencia declarada del puente y el plazo de cada negocio. Puede elegir a quién atender y explicar por qué.")
item(507, "Qué demuestra la primera versión", "El aviso regional, las vías y los mercados tienen fuentes públicas. Los 30 negocios, sus pedidos y sus resultados son ficticios. En el turno de una hora, la IA alcanzó a dos de los cuatro casos urgentes y la alerta distrital alcanzó a uno.")
panel(X, 605, BODY, 107, "La decisión para la hackathon", "Se puede demostrar el flujo completo desde el navegador. El siguiente gasto se justifica si en campo el asesor encuentra pedidos modificables a tiempo y el margen que se conserva cubre el costo de intervenir.", LIME)
link(X, 746, "Abrir la demo privada", CODE)
link(X + 191, 746, "Consultar las fuentes históricas", SOURCES)
pdf.showPage()

page(2, "Primer recorrido por la aplicación", "Prueba la demo en cinco minutos",
     "Cada integrante puede hacer el recorrido desde GitHub con su propia cuenta. El turno manual se guarda en el navegador de cada persona.")
item(168, "1. Abre tu entorno privado", "Acepta la invitación al repositorio. Usa el enlace «Abrir Codespaces» de abajo, deja la rama main y pulsa «Create codespace». Espera a que aparezca la vista previa.")
item(241, "2. Si aparece el editor, abre el puerto 8000", "En «Ports / Puertos», busca «8000 · Vigía Virú». Comprueba que diga «Private» y pulsa el globo «Open in Browser». Para el equipo, comparte el enlace al repositorio o a Codespaces. Cada persona abre su propio entorno.")
item(327, "3. Registra una atención", "Abre «Mesa de atención». Deja «Modelo de IA» y distrito «Todos». Selecciona V19, pulsa «Registrar atención», elige «Verificar el despacho con el negocio» y confirma. En un turno nuevo, los minutos disponibles pasan de 60 a 54.")
item(414, "4. Comprueba qué hubiera pasado con otra lista", "En «Ensayo comparativo», elige «60 min». En «Auditar el orden de atención», cambia de «Modelo de IA» a «Alerta distrital». Busca V19 en las dos listas. El ensayo automático funciona con independencia de tu turno manual.")
shot_width = 280
shot_height = shot_width * 1000 / 1440
pdf.drawImage(str(HERE / "mesa.png"), X, H - 495 - shot_height, width=shot_width, height=shot_height, mask="auto")
words(X + shot_width + 16, 502, "Dónde mirar", 210, 13, 18, True, TEAL)
words(X + shot_width + 16, 534, "Arriba a la derecha, «Mi turno» muestra cuánto tiempo queda. Debajo del mapa, «Cola de atención» presenta los negocios. Al elegir uno, su ficha explica el orden y ofrece registrar la gestión.", BODY - shot_width - 16, 10.1, 15, max_h=130)
words(X, 706, "Al terminar, abre tus Codespaces, entra al menú de tu entorno y pulsa «Stop codespace». Puedes retomarlo allí después.", BODY, 10, 15, False, GRAY, 37)
link(X, 755, "Abrir Codespaces", CODE)
link(X + 147, 755, "Mis Codespaces", "https://github.com/codespaces")
link(X + 285, 755, "Guía de puertos privados", PORTS)
pdf.showPage()

page(3, "Del aviso al resultado", "Cómo se salvaría una entrega",
     "Este es el recorrido propuesto para V19 en campo. En la demo puedes revisar la ficha y registrar la gestión. En el piloto, cada persona tendría que confirmar lo que ocurrió.")
stages = [
    ("1", "Agencia", "Activa el seguimiento de un corredor", "Un aviso regional pone al equipo en alerta. La agencia contrasta el estado del tramo con reportes fechados y asigna un turno."),
    ("2", "Comerciante", "Declara qué pedido depende del puente", "Indica origen, días de reserva y hora límite para cambiar el despacho. Si desconoce la ruta, el asesor registra esa incertidumbre."),
    ("3", "Aplicación", "Propone el orden de atención", "Combina la reserva y el cruce declarado. La ficha muestra la razón de la prioridad y el tiempo disponible para actuar."),
    ("4", "Asesor", "Comprueba si queda una alternativa", "Pregunta si el camión ya salió. Con el comerciante, verifica la hora y el costo de adelantar el pedido o cotizar una reposición local."),
    ("5", "Comerciante", "Elige la opción y confirma la entrega", "Si el nuevo flete consumiría todo el margen, puede declinar. Si acepta, registra hora, cantidad recibida y costo adicional."),
    ("6", "Agencia", "Comprueba el resultado", "Cierra como entrega confirmada, fallida o pendiente. Cuenta negocios únicos y vincula el costo con el resultado del seguimiento."),
]
for i, (n, role, title, content) in enumerate(stages):
    top = 167 + 89 * i
    rect(X, top, BODY, 75, PALE if i % 2 == 0 else "#F6F7F3")
    rect(X, top, 4, 75, TEAL)
    words(X + 12, top + 10, n, 27, 16, 21, True, TEAL)
    words(X + 38, top + 12, role, 94, 10.5, 15, True, TEAL)
    words(X + 134, top + 8, title, BODY - 146, 11.5, 16, True)
    words(X + 134, top + 30, content, BODY - 148, 9.5, 13.3, max_h=41)
    if i < len(stages) - 1:
        arrow(X + 18, top + 76, top + 85)
panel(X, 704, BODY, 79, "Lo que ocurre al pulsar «Confirmar atención»", "Se guarda una gestión simulada. El asesor realizaría la llamada en campo y el comerciante mantendría la decisión y el contacto con su proveedor.", LIME, 10)
pdf.showPage()

page(4, "La IA y la prueba comparativa", "¿La ruta mejora las primeras diez?",
     "El ensayo fija los mismos 30 negocios, el mismo aviso, los mismos plazos y seis minutos por gestión. En una hora solo cambia el orden de las diez atenciones.")
table(161, [128, 182, BODY - 310], ["Qué usa la lista", "Urgentes a tiempo en Virú", "Promedio por turno en 500 grupos simulados"], [
    ("Alerta distrital", "1 de 4  ·  25 %", "0,82"),
    ("Inventario", "1 de 4  ·  25 %", "1,42"),
    ("Inventario y ruta (IA)", "2 de 4  ·  50 %", "1,59"),
], 43)
item(343, "Qué calcula el modelo", "Una regresión logística estima, con los días de reserva y el cruce declarado (sí, no o sin confirmar), la probabilidad de que un contacto oportuno evite el faltante completo. Aprendió de 30.000 casos generados por el simulador.")
item(427, "Cómo se verifica el minuto de atención", "La lista omite a quien ya no puede ser atendido antes del cierre. En el turno automático, V19 queda cuarto con la IA. La atención termina en el minuto 24 y su plazo vence en el 30. La alerta deja a V19 fuera de las diez llamadas.")
rect(X, 519, BODY, 79, TEAL)
for i, (a, b) in enumerate([("06 min", "V17"), ("12 min", "V09"), ("18 min", "V06"), ("24 min", "V19 atendido"), ("30 min", "Límite de V19")]):
    col = X + 12 + i * (BODY - 15) / 5
    words(col, 536, a, 95, 13, 17, True, LIME if i >= 3 else WHITE)
    words(col, 564, b, 95, 8.8, 12, False, WHITE)
item(621, "Cuánto aporta averiguar la ruta", "Frente al inventario solo, la IA ganó en el 26,2 % de los 500 grupos, empató en el 62,8 % y perdió en el 11,0 %. El aporte medio fue de 0,18 casos por hora. Frente al distrito fue de 0,77. Los 500 grupos provienen del mismo simulador.")
words(X, 718, "Una urgencia es un negocio cuyo faltante completo sería evitable si lo atienden a tiempo. El resultado queda oculto al asesor. La IA omitió dos de los cuatro urgentes en Virú.", BODY, 9.8, 14, False, GRAY, 45)
link(X, 764, "Revisar el protocolo del ensayo", MODEL)
pdf.showPage()

page(5, "Inversión y beneficio", "¿Cuánto cuesta y quién gana?",
     "Son presupuestos en soles para decidir si se financia una prueba. Cada cálculo distingue el tiempo del equipo, el margen del comerciante y el resultado financiero de la Caja.")
table(162, [118, 277, BODY - 395], ["Etapa", "Qué incluye", "Costo estimado"], [
    ("Piloto de 48 h", "24 h del equipo × S/ 20, 2 h de asesor × S/ 25 y S/ 120 de movilidad y materiales.", "S/ 650"),
    ("Preparación única", "32 h de preparación × S/ 35 y 8 horas-persona de capacitación × S/ 25.", "S/ 1.320"),
    ("100 intentos", "10 min por negocio × S/ 25/h, más 2 h de coordinación y S/ 30 de gastos.", "S/ 496,67"),
], 57)
words(X, 381, "El piloto supone equipo en Virú. Si aportan sus horas, el desembolso sería S/ 120. Los diez minutos operativos incluyen intentos fallidos y seguimiento. El reloj de la demo usa seis minutos por atención.", BODY, 9.7, 14, False, GRAY, 45)
item(444, "Comerciantes · ejemplo por 100 intentos", "Si responden 75, hay 15 pedidos en riesgo y en el 40 % de esos casos la gestión ayuda de forma adicional, serían 6 titulares beneficiados. A S/ 90 de margen neto por éxito, conservarían S/ 540. Restando la operación quedarían S/ 43,33 de valor conjunto, antes de la preparación inicial.")
item(554, "Caja Trujillo · ejemplo por episodio", "Con S/ 1 millón de saldo expuesto y S/ 5.000 de costo total del episodio, haría falta reducir la pérdida crediticia neta en 0,50 puntos porcentuales para cubrirlo. Con la reducción inicial de cero que muestra la demo, el resultado es –S/ 5.000.")
panel(X, 650, BODY, 91, "Qué se mediría para cambiar esos supuestos", "Al comerciante se le preguntaría por el margen de las unidades vendidas, el flete, la merma y los recargos. La Caja mediría el costo por atención y la pérdida neta de recuperaciones a 30, 60 y 90 días frente a agencias comparables.", PALE, 10.1)
link(X, 759, "Abrir el presupuesto y la ficha de campo en GitHub", BUDGET)
pdf.showPage()

page(6, "Piloto de 48 horas", "Qué se puede comprobar en dos días",
     "El piloto buscaría reconstruir 12 pedidos con comerciantes que acepten participar. La demo se presenta sin llamadas. El trabajo de campo permitiría decidir si vale la pena desplegarla.")
panel(X, 166, BODY, 92, "Día 1 · Reconstruir la decisión", "Buscar variedad de mercados, rutas y existencias. Registrar por código el pedido, el origen, la reserva y el último momento real para cambiarlo. Anotar también pedidos sin riesgo, rechazos e intentos sin respuesta.")
panel(X, 272, BODY, 106, "Día 2 · Comprobar qué llegó", "Preguntar cuándo llegó, qué cantidad llegó, qué alternativa existía y a qué costo. Con permiso, contrastar horarios o cotizaciones con un comprobante o el proveedor. Mantener datos de contacto fuera del repositorio. Separar confirmados, declarados y sin verificar.")
item(401, "Comparar las tres listas con el mismo reloj", "Preparar primero los tres órdenes sin mirar los desenlaces. Después, otra persona revisa los pedidos y sus horas. Para cada lista, contar cuántas gestiones habrían terminado antes del plazo y cuántos casos útiles quedaron fuera. Registrar los minutos reales que toma averiguar la ruta.")
item(502, "Ponerle soles a una decisión", "Si un pedido alternativo permite vender 20 unidades con S/ 3 de margen por unidad y cuesta S/ 18 extra, el margen protegido sería S/ 42. Si el comerciante ya tenía esa alternativa confirmada antes del contacto, la ganancia adicional atribuible a la gestión es cero.")
panel(X, 608, BODY, 112, "Qué justificaría la siguiente inversión", "Si los pedidos tienen plazos verificables y la ruta mejora la atención por hora frente a preguntar solo el inventario, probar en una agencia. Si la ruta cuesta más de lo que aporta, conservar el orden por inventario. Doce historias permiten comprobar el proceso. Para atribuir el beneficio a la llamada se requiere una comparación prospectiva más amplia.", LIME, 10.1)
link(X, 754, "Ver las hojas Pedidos y Guía de campo", BUDGET)
pdf.showPage()

page(7, "Alcance y expansión regional", "De doce pedidos a varias regiones",
     "La unidad de impacto es un negocio adicional que recibe ayuda útil a tiempo en un episodio. Se cuenta una vez por episodio, aunque tenga varias llamadas o varios pedidos.")
item(166, "De la demo al despliegue", "Hoy hay 30 negocios simulados y cero beneficiarios reales verificados. El primer piloto busca 12 comerciantes. Una agencia podría probar 100 intentos por episodio. El supuesto intermedio daría seis negocios adicionales. Después se repetiría en un mercado de Chiclayo y un corredor de Piura.")
item(265, "¿Qué volumen podría alcanzar la Caja?", "En 2017, un representante de Caja Trujillo reportó 10.247 clientes empresariales afectados por El Niño. Esa cifra sirve para dimensionar un episodio comparable. Multiplicamos afectados por cobertura y por la mejora efectiva frente a la atención habitual.")
table(355, [146, 86, 137, BODY - 369], ["Escenario del episodio", "Cobertura", "Mejora efectiva", "Negocios adicionales"], [
    ("Cobertura inicial", "40 %", "5 puntos", "205"),
    ("Varias agencias", "60 %", "10 puntos", "615"),
    ("Cobertura amplia", "80 %", "20 puntos", "1.640"),
], 39)
words(X, 526, "El escenario intermedio da 10.247 × 0,60 × 0,10 ≈ 615. Alcanzar al 60 % supone llegar a unos 6.148 negocios. Si se intentan seis por hora y todos responden, harían falta más de 1.024 horas de asesor. Para ayudar a 1.000 adicionales se requieren 16,3 puntos de mejora.", BODY, 10.2, 15, False, GRAY, 64)
item(602, "Qué cambia al abrir otra región", "Identificar su punto de interrupción, verificar fuentes y horarios, y volver a medir el costo y la mejora frente a la operación local. Medir las altas voluntarias y los clientes activos a 90 días por separado si la Caja quiere evaluar captación.")
words(X, 697, "Para revisar las cifras y sus supuestos", BODY, 11, 16, True, TEAL)
link(X, 729, "Declaración de Caja Trujillo (2017)", HISTORY)
link(X + 263, 729, "Aviso, lluvia, vías y mercados", SOURCES)
link(X, 758, "Ensayo original de diez llamadas", REPO + "/blob/main/prueba_viru/README.md")
link(X + 263, 758, "Repositorio privado del equipo", REPO)
pdf.showPage()

page(8, "Datos y lectura de las pantallas", "De dónde sale lo que ves en pantalla",
     "El caso recrea una decisión al 14 de marzo de 2017 en el corredor Chao, Virú y Trujillo. Conservar la fecha de cada fuente permite saber qué hubiera podido conocer un asesor en ese momento.")
table(167, [143, 172, BODY - 315], ["Dato", "Origen", "Uso en la demo"], [
    ("Aviso de lluvias", "Aviso 036 de SENAMHI, emitido el 14 de marzo.", "Pone a los tres distritos bajo el mismo aviso regional."),
    ("Lluvia histórica", "Lluvia diaria NASA POWER y boletín regional del SENAMHI.", "Contexto retrospectivo. La lluvia reconstruida queda fuera del modelo."),
    ("Vía y puente", "PE-1N de Provías y puentes del inventario MTC / IDEP.", "Ubican el corredor. El colapso del 18 de marzo se documentó después."),
    ("Mercados", "Directorio de mercados del INEI de 2016.", "Identifica los mercados de Chao, Virú y Palermo. Las relaciones de compra se simulan."),
    ("Pedidos y resultados", "30 negocios ficticios, diez por distrito.", "El simulador asigna proveedor, reserva, demoras, plazos y desenlaces."),
], 57)
item(507, "En «Modelo y fuentes»", "Puedes revisar las variables que usa la IA y los enlaces a los organismos públicos. El mapa muestra el corredor. Para saber si el envío de un comerciante pasa por el puente hay que preguntárselo y verificar el pedido.")
item(593, "En «Impacto y escala»", "Cambia el margen diario de S/ 70 a S/ 40. En 60 minutos, el día adicional de faltante evitado en la simulación pasa a valer S/ 40 con costo extra cero. Ajusta aparte la pérdida evitada para la Caja y la cobertura regional.")
words(X, 684, "El estudio inicial del repositorio cuenta llamadas útiles sin plazos y usa una regla fija para la ruta. La pantalla «Ensayo comparativo» agrega un reloj y usa una regresión logística. Los resultados de cada estudio responden a su propio protocolo.", BODY, 9.8, 14, False, GRAY, 50)
link(X, 753, "Inventario de fuentes y descargas", SOURCES)
link(X + 259, 753, "Datos de los 30 negocios simulados", REPO + "/blob/main/prueba_viru/resultados/negocios_30.csv")
pdf.showPage()
pdf.save()
