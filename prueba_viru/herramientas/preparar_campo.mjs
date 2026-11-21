import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import path from "node:path";
import fs from "node:fs/promises";

const deps = createRequire(path.resolve(process.argv[2], "package.json"));
const { Workbook, SpreadsheetFile } = await import(pathToFileURL(deps.resolve("@oai/artifact-tool")));
const directory = path.resolve(process.argv[3] || ".");
const wb = Workbook.create();
const model = wb.worksheets.add("Economía");
const field = wb.worksheets.add("Pedidos");
const guide = wb.worksheets.add("Guía de campo");
const ink = "#14394A", teal = "#176B67", light = "#DBEEE9", blue = "#19528B", pale = "#F0F6FA";
const money = '"S/ "#,##0.00;[Red]("S/ "#,##0.00);"S/ "0.00';
const val = (sheet, cell, v) => {sheet.getRange(cell).values = [[v]];};
const formula = (sheet, cell, f) => {sheet.getRange(cell).formulas = [["=" + f]];};
function merged(s, range, v) { const r = s.getRange(range); r.merge(); val(s,range.split(":")[0],v); }
function header(s, range) { let f=s.getRange(range).format; f.fill=teal; f.font.color="#FFFFFF"; f.font.bold=true; f.rowHeight=22; }
function title(s, range, v) { merged(s,range,v); const f=s.getRange(range).format;f.font.bold=true;f.font.size=16;f.font.color=ink;f.rowHeight=29; }
function edit(s, range) { const f=s.getRange(range).format;f.fill=pale;f.font.color=blue; }
function result(s, range) { const f=s.getRange(range).format;f.fill=light;f.font.color=ink;f.font.bold=true; }
for(const sheet of [model,field,guide]) {sheet.showGridLines=false;}
model.getRange("A:A").format.columnWidth=49;
model.getRange("B:D").format.columnWidth=16;
title(model,"A2:D2","Virú  /  ¿Cuánto vale una activación?");
merged(model,"A3:D3","Supuestos editables en azul. Cada activación intenta contactar comercios distintos.");
model.getRange("A5:D5").values=[["Por cada activación","Conservador","Intermedio","Favorable"]];header(model,"A5:D5");
const modelLabels={6:"Comercios únicos con intento de contacto",7:"Proporción contactada",8:"Con pedido en riesgo entre los contactados",9:"Ayuda adicional efectiva entre pedidos en riesgo",10:"Margen neto protegido por éxito (S/)",11:"Gastos de comerciantes en intentos fallidos (S/ totales)",13:"Comercios contactados",14:"Pedidos en riesgo (uno por comercio)",15:"Titulares con ayuda adicional (promedio)",16:"Beneficio neto conjunto de comerciantes (S/)",17:"Costo operativo de la Caja (S/)",18:"Beneficio de comerciantes menos costo operativo (S/)",19:"Beneficio por éxito para cubrir el costo total (S/)",20:"Beneficio propio que necesita la Caja por activación (S/)",21:"Beneficio propio observado de la Caja (S/, opcional)",22:"Resultado neto de la Caja, si se midió (S/)",25:"Horas del equipo local (2 × 2 días × 6 h)",26:"Valor hora del equipo (S/)",27:"Horas de asesor en el ensayo",28:"Valor hora del asesor (S/)",29:"Movilidad local del equipo (S/)",30:"Telefonía y materiales del ensayo (S/)",31:"Efectivo si todo el tiempo es aportado (S/)",32:"Costo total de aprender en 48 horas (S/)",35:"Minutos medios por comercio intentado, con seguimiento",36:"Horas de coordinación fija por activación",37:"Telefonía y gastos por activación (S/)",38:"Horas para preparar el proceso manual",39:"Tarifa de preparación (S/ por hora)",40:"Horas-persona de capacitación",41:"Preparación y capacitación por única vez (S/)"};
for(const [r,v] of Object.entries(modelLabels))val(model,"A"+r,v);
const inputs={6:[100,100,100],7:[.60,.75,.90],8:[.10,.20,.30],9:[.25,.40,.60],10:[40,90,160],11:[0,0,0]};
for(const [r,v] of Object.entries(inputs))model.getRange("B"+r+":D"+r).values=[v];
edit(model,"B6:D11");edit(model,"B21:D21");model.getRange("B7:D9").setNumberFormat("0%");
const costInputs={25:24,26:20,27:2,28:25,29:100,30:20,35:10,36:2,37:30,38:32,39:35,40:8};
for(const [r,v] of Object.entries(costInputs)){val(model,"B"+r,v);edit(model,"B"+r);}
for(const [r,v] of [[24,"Presupuesto del ensayo local de 48 horas"],[34,"Operación manual y preparación inicial"]]){merged(model,"A"+r+":D"+r,v);header(model,"A"+r+":D"+r);}
for(const [r,f] of [[31,"SUM(B29:B30)"],[32,"B25*B26+B27*B28+B31"],[41,"B38*B39+B40*B28"]])formula(model,"B"+r,f);
for(const c of "BCD"){
 const calc={13:c+"6*"+c+"7",14:c+"13*"+c+"8",15:c+"14*"+c+"9",16:c+"15*"+c+"10-"+c+"11",17:"("+c+"6*$B$35/60+$B$36)*$B$28+$B$37",18:c+"16-"+c+"17",19:'IF('+c+'15>0,('+c+'17+'+c+'11)/'+c+'15,"")',20:c+"17",22:'IF(ISNUMBER('+c+'21),'+c+'21-'+c+'17,"")'};
 for(const [r,f] of Object.entries(calc))formula(model,c+r,f);
}
for(const r of [5,15,18,22,32,41])if(r!==5)result(model,"A"+r+":"+(r>=32?"B":"D")+r);
model.getRange("B13:D15").setNumberFormat("0.0");for (const r of [10,11,16,17,18,19,20,21,22])model.getRange("B"+r+":D"+r).setNumberFormat(money);
for(const r of [26,28,29,30,31,32,37,39,41])model.getRange("B"+r).setNumberFormat(money);
merged(model,"A43:D43","S/ 0 de gastos fallidos es un supuesto. Sustituir con el total pagado en intentos sin éxito.");
merged(model,"A44:D44","El presupuesto supone equipo en Virú. Cotizar aparte viajes interprovinciales y alojamiento.");
merged(model,"A45:D45","El beneficio del comerciante es margen protegido después de sus costos. La Caja requiere medición propia.");

field.getRange("A:A").format.columnWidth=54;field.getRange("B:N").format.columnWidth=24;
title(field,"A2:E2","Pedidos  /  una columna por comerciante");
merged(field,"A3:G3","B es un ejemplo ficticio excluido de totales. Registrar un pedido por titular. Usar la misma unidad en toda la columna.");
field.getRange("A4:N4").values=[["Ficha","EJEMPLO",...Array.from({length:12},(_,i)=>"P"+String(i+1).padStart(2,"0"))]];header(field,"A4:N4");
const fields={5:"Consentimiento verbal",6:"Tipo de caso",7:"Producto, unidad y mercado",8:"Qué ya haría el comerciante por su cuenta",9:"Llegada prevista del despacho original",10:"Hora límite y decisión del comprador si se retrasa",11:"Acción adicional del asesor y hora",12:"Cotización, hora de llegada y compromiso del proveedor",13:"Referencia anónima del pedido y del plan inicial",14:"Demora original y límite corroborados",15:"Unidades comprometidas en la ventana del pedido",16:"Unidades de stock asignables",17:"Unidades que aún cubriría con su plan habitual",18:"Unidades restantes aceptadas más tarde o sustituidas",19:"Precio de venta habitual por unidad (S/)",20:"Costo variable habitual por unidad (S/)",21:"Merma neta en riesgo bajo el plan habitual (S/)",22:"Unidades de venta en riesgo",23:"Pérdida económica con el plan habitual (S/)",24:"Unidades compradas o adelantadas en la acción",25:"Unidades de venta recuperadas antes del límite",26:"Sobrecosto por unidad comprada o adelantada (S/)",27:"Otros costos adicionales, incluidos los fallidos (S/)",28:"Merma neta evitada con la acción (S/)",29:"Ganancia incremental estimada del comerciante (S/)",30:"Entrega, costos y desenlace documentados",31:"La ayuda cambió la decisión habitual",32:"Evidencia anónima de ejecución, venta o cancelación",33:"Estado de la acción",34:"Saldo estimado en casos en vivo documentados (S/)",36:"Titulares con saldo positivo en casos documentados",37:"Saldo estimado total en casos en vivo documentados (S/)",38:"Casos en vivo con saldo documentado, incluso cero"};
for(const [r,v] of Object.entries(fields))val(field,"A"+r,v);
const example={5:"Sí",6:"Ejercicio",7:"Tomate / kg / Virú",8:"Esperar el despacho original",9:"Día 2, 12:00",10:"Día 2, 08:00; cancelaría saldo",11:"Cotizar reposición local",12:"60 kg antes de 08:00",13:"Caso ficticio",14:"Sí",15:80,16:20,17:0,18:0,19:4.5,20:3,21:0,24:60,25:60,26:.30,27:18,28:0,30:"No",31:"Sí",32:"Ejemplo de cálculo",33:"Solo cotizada"};
for(const [r,v] of Object.entries(example))val(field,"B"+r,v);
for(const [a,b] of [[5,21],[24,28],[30,33]])edit(field,"C"+a+":N"+b);
for(const r of [22,23,29,34,36,37,38])result(field,"A"+r+":"+(r>=36?"B":"N")+r);
for(const [r,choices] of [[5,["Sí","No"]],[6,["En vivo","Ejercicio","Histórico"]],[14,["Sí","No"]],[30,["Sí","No"]],[31,["Sí","No"]],[33,["Ejecutada","Fallida","Solo cotizada","Sin acción"]]])field.getRange("C"+r+":N"+r).dataValidation={rule:{type:"list",values:choices}};
for(const c of "BCDEFGHIJKLMN"){
 const q=n=>c+n;
 formula(field,q(22),'IF(OR(COUNT('+q(15)+':'+q(18)+')<4,MIN('+q(15)+':'+q(18)+')<0),"",MAX(0,'+q(15)+'-SUM('+q(16)+':'+q(18)+')))');
 formula(field,q(23),'IF(OR(NOT(ISNUMBER('+q(22)+')),COUNT('+q(19)+':'+q(21)+')<3,MIN('+q(19)+':'+q(21)+')<0),"",'+q(22)+'*('+q(19)+'-'+q(20)+')+'+q(21)+')');
 formula(field,q(29),'IF(OR(NOT(ISNUMBER('+q(23)+')),COUNT('+q(24)+':'+q(28)+')<5,MIN('+q(24)+':'+q(25)+')<0,MIN('+q(27)+':'+q(28)+')<0,'+q(25)+'>'+q(22)+','+q(25)+'>'+q(24)+','+q(28)+'>'+q(21)+'),"",'+q(25)+'*('+q(19)+'-'+q(20)+')+'+q(28)+'-'+q(24)+'*'+q(26)+'-'+q(27)+')');
 formula(field,q(34),'IF(AND('+q(5)+'="Sí",'+q(6)+'="En vivo",'+q(8)+'<>"",'+q(13)+'<>"",'+q(14)+'="Sí",'+q(30)+'="Sí",'+q(32)+'<>"",OR('+q(33)+'="Ejecutada",'+q(33)+'="Fallida",'+q(33)+'="Sin acción"),ISNUMBER('+q(29)+'),OR('+q(31)+'="Sí",'+q(31)+'="No")),IF('+q(31)+'="Sí",'+q(29)+',MIN(0,'+q(29)+')),"")');
}
for(const [r,f] of [[36,'COUNTIF(C34:N34,">0")'],[37,'IF(COUNT(C34:N34)=0,"",SUM(C34:N34))'],[38,'COUNT(C34:N34)']])formula(field,"B"+r,f);
for(const r of [19,20,21,23,26,27,28,29,34])field.getRange("B"+r+":N"+r).setNumberFormat(money);field.getRange("B37").setNumberFormat(money);
for(const r of [7,8,9,10,11,12,13,32]){field.getRange("B"+r+":N"+r).format.wrapText=true;field.getRange("A"+r+":N"+r).format.rowHeight=37;}
field.freezePanes.freezeRows(4);

guide.getRange("A:A").format.columnWidth=29;guide.getRange("B:B").format.columnWidth=103;
title(guide,"A2:B2","Guía de campo  /  Virú en 48 horas");
const notes=[
["Antes de reclutar","Dos personas locales. Mercado La Alameda, calle La Alameda s/n, Virú. Pedir acceso a la administración o reclutar voluntarios en horario confirmado. Registrar el número de invitaciones y rechazos aparte."],
["Día 1 · selección","Invitar a 12 titulares de puestos con pedidos para las siguientes 24 h. Buscar 4 de fruta, 4 de verdura y 4 de otros alimentos; incluir despachos locales y de fuera. Incluir pedidos que llegan sin problemas."],
["Abrir la conversación","“Estamos probando con pedidos reales si se puede reducir una pérdida por retraso. ¿Podemos revisar un pedido sin anotar nombres? ¿Qué haría usted normalmente si se atrasa?” El equipo se presenta como participante de la hackathon."],
["Fijar una referencia","Antes de sugerir nada, anotar hora, stock, proveedor, plan habitual y tolerancia del comprador. Para ventas sin pedido firme, usar como rango días comparables y preguntar por compras pospuestas o sustituidas. Para la cifra principal, usar solo demanda corroborada."],
["Acción comprobable","Con permiso del comerciante, cotejar su pedido con proveedor o transportista y confirmar stock, precio, cantidad, llegada y vigencia de la oferta. Intentar adelantar un lote pequeño, reservarlo localmente o compartir un flete si alcanza para todos. Decide y compra el titular."],
["Día 2 · cierre","Registrar llegada del original y del suplente, kg efectivamente vendidos, merma y costo. Preguntar si el comprador habría esperado. Corroborar con pedido, guía, ticket o mensaje fechado, con datos personales tapados. Anotar también los fallos."],
["Si el pedido llega bien","Reportar el pedido normal. En un ejercicio separado, plantear una demora de 24 h con ese pedido y pedir dos cotizaciones reales. Rotular Ejercicio y Solo cotizada, incluso si el proveedor confirma la oferta."],
["Si solo hay antecedentes","Reconstruir el último atraso con boleta o mensajes como Histórico. La intervención propuesta a posteriori se reporta como estimación. Un ejercicio o un histórico nunca suma a los beneficiarios en vivo."],
["Qué incluir en costos","Costo variable por unidad incluye compra y gastos variables habituales. El sobrecosto se aplica sobre todo lo adelantado o comprado. Sumar flete extra, tiempo o merma de excedentes irrecuperables en otros costos. Registrar el costo pagado aunque el plan falle."],
["Pérdidas por merma","Anotar a costo de compra menos recuperación o valor de rescate. Respaldar cantidades y no volver a cargar pérdidas ya recogidas en otras partidas. Usar cero explícito cuando corresponda."],
["Interpretar la cifra","El saldo depende del plan habitual registrado y de qué se habría perdido. La entrega y los pagos se observan; el beneficio incremental se estima. Cuando hay duda sobre la compra posterior, recalcular con las unidades dudosas en la fila 18. El saldo puede ser negativo."],
["Alcance y pendientes","Una columna por titular distinto; el ejemplo nunca entra al total. Reportar entrevistados, pedidos en riesgo, acciones cotizadas, ejecutadas y titulares con saldo positivo. Declarar cualquier desembolso y caso pendiente fuera del saldo documentado."],
["Decisión de continuidad","Para un siguiente piloto, buscar al menos 3 de 12 con alternativa positiva confirmada y 2 corroboraciones independientes. Con interrupción real, requerir además 2 ejecuciones con saldo positivo y que el saldo conjunto supere el costo operativo equivalente. Son umbrales propuestos, no prueba poblacional."],
["Antecedente de Virú","SUTRAN documentó restricciones en la alternativa por La Alameda tras el colapso de 2017. Consultar hoy el Mapa Interactivo de Alertas y confirmar con el transportista antes de valorar una opción."],
["Municipalidad de Virú","https://www.gob.pe/institucion/muniviru/sedes"],
["SUTRAN · mapa oficial","https://www.gob.pe/institucion/sutran/campa%C3%B1as/95494-mapa-interactivo-de-alertas"],
["Fuente de cifras económicas","Todos los montos, tasas y horas precargados son supuestos para decidir cuánto invertir. El ejemplo no corresponde a una venta ni a una tarifa medida. Reemplazarlos por cotizaciones y tiempos del equipo."]
];
guide.getRange("A4:B4").values=[["Momento","Aplicación en el mercado"]];header(guide,"A4:B4");
guide.getRange("A5:B"+(4+notes.length)).values=notes;
guide.getRange("A5:B"+(4+notes.length)).format.wrapText=true;guide.getRange("A5:B"+(4+notes.length)).format.verticalAlignment="center";guide.getRange("A5:B"+(4+notes.length)).format.rowHeight=54;
guide.getRange("A5:A"+(4+notes.length)).format.font.bold=true;
wb.recalculate();
function check(sheet,cell,wanted){const v=sheet.getRange(cell).values[0][0];if(typeof wanted==="number"? Math.abs(v-wanted)>0.00001||typeof v!=="number":v!==wanted){throw Error(cell+" expected "+wanted+" found "+v);}}
check(model,"B32",650);check(model,"B41",1320);check(model,"C15",6);check(model,"C17",496+2/3);check(model,"C18",43+1/3);
check(field,"B23",90);check(field,"B29",54);check(field,"B36",0);check(field,"B38",0);
await fs.mkdir(directory,{recursive:true});
const preview=await wb.render({sheetName:"Economía",range:"A2:D22",scale:1.15,format:"png"});
await fs.writeFile(path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\/(.:)/,"$1")),"vista_campo.png"),new Uint8Array(await preview.arrayBuffer()));
const output=await SpreadsheetFile.exportXlsx(wb);await output.save(path.join(directory,"Viru_piloto_48h.xlsx"));
