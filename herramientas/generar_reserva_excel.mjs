// Genera la plantilla independiente de la mesa del comité.
import {createRequire} from 'node:module';
import {pathToFileURL, fileURLToPath} from 'node:url';
import fs from 'node:fs/promises';
const require = createRequire(import.meta.url);
const {Workbook, SpreadsheetFile} = await import(pathToFileURL(require.resolve('@oai/artifact-tool')));
const book=Workbook.create(), s=book.worksheets.add('Reserva Chiclayo');
s.showGridLines=false;
const all=s.getRange('A1:C20'); all.format.font={name:'Roboto',size:11,color:'#241D1D'};all.format.rowHeight=25;
for(const [c,w] of [['A',39],['B',22],['C',76]])s.getRange(c+'1').format.columnWidth=w;
function row(n,a,b,c){s.getRange('A'+n+':C'+n).values=[[a,b,c]];}
function formula(n,f){s.getRange('B'+n).formulas=[[f]];}
function header(n,t){s.mergeCells('A'+n+':C'+n);s.getRange('A'+n).values=[[t]];const fmt=s.getRange('A'+n+':C'+n).format;fmt.fill='#AA1E18';fmt.font={name:'Roboto',bold:true,color:'#FFFFFF',size:13};}
header(1,'Vigía  /  Mercado Modelo de Chiclayo');
row(2,'Condiciones simuladas','Valor','En las celdas amarillas puedes probar los cambios de la demo.');
row(3,'Precio total del traslado (S/)',240,'Incluye traslado y almacén.');
row(4,'Tope de la Caja (S/)',60,'El comité conserva la autorización.');
row(5,'Puestos inscritos',8,'Ordenados por hora de confirmación.');
row(6,'Jabas por puesto',3,'Se asignan lotes completos.');
row(7,'Aporte por puesto con espacio (S/)',20,'Solo participa quien tiene cupo.');
row(8,'Aporte de la asociación (S/)',0,'Alterna 0 y 20.');
row(9,'Capacidad del almacén (jabas)',24,'Alterna 24 y 12.');
row(10,'Estado del camión','Disponible','Usa Disponible, Solo cotiza o Ya salió.');
for(const [r,values] of [[8,['0','20']],[9,['24','12']],[10,['Disponible','Solo cotiza','Ya salió']]])s.getRange('B'+r).dataValidation={rule:{type:'list',values}};
s.getRange('B8:B10').format.fill='#FFF1C2';header(12,'Resultado del ejercicio');
for(const [r,label,f,note] of [
[13,'Puestos con espacio','=MIN(B5,INT(B9/B6))','Capacidad antes de comprobar el estado del camión.'],
[14,'Aportes de puestos (S/)','=B13*B7','Solo suman los puestos con espacio.'],
[15,'Respaldo que se pediría (S/)','=MAX(0,B3-B14-B8)','Importe de referencia, pendiente de autorización.'],
[16,'Faltante sobre el tope (S/)','=MAX(0,B15-B4)','Cero indica que el presupuesto alcanza.'],
[17,'Puestos con plan viable','=IF(AND(B10="Disponible",B16=0),B13,0)','Con salida confirmada y financiamiento suficiente.'],
[18,'Jabas con plan viable','=B17*B6','La recepción física se comprobaría en campo.']]){row(r,label,null,note);formula(r,f);}
s.getRange('A18:C18').format.fill='#FFE6A2';
s.freezePanes.freezeRows(2);
const out=await SpreadsheetFile.exportXlsx(book);
await out.save(fileURLToPath(new URL('../docs/Reserva_Chiclayo.xlsx',import.meta.url)));
if(process.argv[2]){const img=await book.render({sheetName:'Reserva Chiclayo',range:'A1:C18',scale:1.2,format:'png'});await fs.writeFile(process.argv[2],new Uint8Array(await img.arrayBuffer()));}
