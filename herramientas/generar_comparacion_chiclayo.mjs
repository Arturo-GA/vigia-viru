// Requiere Node y @oai/artifact-tool. Se ejecuta desde cualquier directorio.
import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath, pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const { Workbook, SpreadsheetFile } = await import(pathToFileURL(require.resolve('@oai/artifact-tool')));
const root = fileURLToPath(new URL('../', import.meta.url));
const book = Workbook.create();
const soles = '"S/ "#,##0.00;[Red]("S/ "#,##0.00);"S/ "0.00';
const percent = '0.00%';
const colors = { ink: '#252321', brand: '#AA1E18', surface: '#F6F3F0', amber: '#FFF1C2' };

function sheet(name, width, totalRows) {
  const page = book.worksheets.add(name);
  const base = page.getRangeByIndexes(0, 0, totalRows, width.length);
  page.showGridLines = false;
  base.format.font = { name: 'Roboto', size: 11, color: colors.ink };
  base.format.rowHeight = 22;
  base.format.verticalAlignment = 'center';
  width.forEach((w, c) => { page.getCell(0, c).format.columnWidth = w; });
  return page;
}

function write(page, address, value) {
  page.getRange(address).values = [[value]];
}

function row(page, r, arr) {
  page.getRangeByIndexes(r - 1, 0, 1, arr.length).values = [arr];
}

function formula(page, address, value) {
  page.getRange(address).formulas = [[value]];
}

function header(page, address) {
  const fmt = page.getRange(address).format;
  fmt.fill = colors.brand;
  fmt.font = { name: 'Roboto', size: 11, bold: true, color: '#FFFFFF' };
  fmt.wrapText = true;
  fmt.rowHeight = 37;
}

function input(page, address) {
  const fmt = page.getRange(address).format;
  fmt.fill = colors.amber;
  fmt.font = { name: 'Roboto', size: 11, color: '#583D08' };
}

function line(page, range, value, height = 28) {
  page.mergeCells(range);
  write(page, range.split(':')[0], value);
  const fmt = page.getRange(range).format;
  fmt.wrapText = true;
  fmt.rowHeight = height;
}

function title(page, range, value) {
  line(page, range, value, 34);
  page.getRange(range).format.font = { name: 'Roboto', size: 19, bold: true, color: colors.ink };
  page.getRange(range).format.fill = '#FFC200';
}

function assertEqual(actual, expected, context) {
  if (typeof actual === 'number' && typeof expected === 'number' && Math.abs(actual - expected) < 1e-8) return;
  if (actual !== expected) throw new Error(context + ': ' + actual + ' ≠ ' + expected);
}

const dist = path.join(root, 'demo_viru', 'dist');
const ctx = vm.createContext({});
ctx.window = ctx;
for (const file of ['datos.js', 'motor.js', 'caso-chiclayo.js']) {
  vm.runInContext(await fs.readFile(path.join(dist, file), 'utf8'), ctx, { filename: file });
}
const caso = ctx.VIGIA_CHICLAYO_CASO;
const { mercados, modelo } = ctx.VIGIA_DATA;
const markets = caso.acciones.map(action => mercados.find(m => m.id === action.mercado));
const measures = markets.map((m, i) => m.medidas.find(o => o.id === caso.acciones[i].medida));
const nClients = markets.reduce((n, m) => n + m.clientes.length, 0);
const finalClient = nClients + 5;
const summary = sheet('Decisión', [27, 24, 15, 16, 24, 15, 16, 17], 28);
const calc = sheet('Cálculo', [27, 25, 16, 15, 16, 15, 13, 13, 15, 13, 17, 15, 28, 18, 18, 17], 23);
const inputs = sheet('Supuestos', [33, 21, 16, 18, 18, 19, 17, 15, 17, 17, 17], 30);
const loans = sheet('Cartera', [22, 33, 30, 18, 17], finalClient + 3);
const refs = sheet('Episodio', [35, 23, 23, 23, 23, 23], 12 + 3 * caso.fuentes.length);
const reserve = 'Reservar fondos';

title(loans, 'A2:D2', 'Cartera de ensayo · Chiclayo');
line(loans, 'A3:D3', 'Préstamos simulados del repositorio. Cada código identifica un cliente ficticio en una sola sede.', 32);
row(loans, 5, ['Código simulado', 'Mercado', 'Giro', 'Saldo pendiente', 'Saldo válido (1/0)']);
header(loans, 'A5:E5');
let clientRow = 6;
for (const m of markets) for (const c of m.clientes) row(loans, clientRow++, [c.id, m.nombre, c.giro, c.saldo]);
for (let r = 6; r <= finalClient; r++) formula(loans, 'E'+r, '=IF(AND(ISNUMBER(D'+r+'),D'+r+'>=0),1,0)');
loans.getRange('D6:D' + finalClient).setNumberFormat(soles);
input(loans, 'D6:D' + finalClient);
loans.freezePanes.freezeRows(5);

title(inputs, 'A2:I2', 'Condiciones comunes para las dos decisiones');
line(inputs, 'A3:I3', 'En amarillo, supuestos editables del ejercicio. Compras futuras, intereses por inversión y gastos de coordinación adicionales se fijan en cero.', 33);
row(inputs, 5, ['Presupuesto por decisión', caso.presupuesto, 'Coef. merma', modelo.merma, 'Coef. días', modelo.dias]);
input(inputs, 'B5'); input(inputs, 'D5'); input(inputs, 'F5');
write(inputs, 'G5', 'Coeficientes válidos');
formula(inputs, 'H5', '=IF(AND(COUNT(D5,F5)=2,MIN(D5,F5)>=0,MAX(D5,F5)<=1),1,0)');
inputs.getRange('B5').setNumberFormat(soles);
inputs.getRange('D5').setNumberFormat(percent); inputs.getRange('F5').setNumberFormat(percent);
row(inputs, 7, ['Escenario', 'Horas disponibles', 'Carta firme (1/0)', 'Ficha Balta (1/0)']);
header(inputs, 'A7:D7');
caso.escenarios.forEach((sc, i) => row(inputs, 8 + i, [sc.nombre, sc.horas, Number(sc.carta), Number(sc.fichaBalta)]));
input(inputs, 'B8:D11');
line(inputs, 'A12:I12', '1 = sí, 0 = no. La carta permite descontar el aporte. La ficha acredita la viabilidad logística en este ensayo. Modelo tiene ficha en los cuatro escenarios.', 29);
row(inputs, 14, ['Mercado', 'Saldo de cartera', 'Clientes', 'Prob. local de inundación', 'Impago base 12 meses', 'Parte irrecuperable', 'Merma sin acción', 'Días de cierre', 'Datos válidos (1/0)']);
header(inputs, 'A14:I14');
markets.forEach((m, i) => {
  const r = 15 + i;
  row(inputs, r, [m.nombre, null, null, m.q, m.pd, m.lgd, m.merma, m.dias]);
  formula(inputs, 'B'+r, '=ROUND(SUMIF(Cartera!$B$6:$B$'+finalClient+',A'+r+',Cartera!$D$6:$D$'+finalClient+'),2)');
  formula(inputs, 'C'+r, '=COUNTIF(Cartera!$B$6:$B$'+finalClient+',A'+r+')');
  formula(inputs, 'I'+r, '=IF(AND(COUNT(D'+r+':H'+r+')=5,MIN(D'+r+':H'+r+')>=0,MAX(D'+r+':G'+r+')<=1,C'+r+'>0,SUMIF(Cartera!$B$6:$B$'+finalClient+',A'+r+',Cartera!$E$6:$E$'+finalClient+')=C'+r+'),1,0)');
});
input(inputs, 'D15:H16');
inputs.getRange('B15:B16').setNumberFormat(soles);
inputs.getRange('D15:G16').setNumberFormat(percent);
row(inputs, 19, ['Mercado', 'Medida candidata', 'Costo total', 'Horas necesarias', 'Aporte carta Balta', 'Merma con acción', 'Días con acción', 'Pérdida evitada¹', 'Impago si se inunda sin medida', 'Impago si se inunda con medida', 'Datos válidos (1/0)']);
header(inputs, 'A19:K19');
measures.forEach((a, i) => {
  const r = 20 + i, m = 15 + i;
  row(inputs, r, [markets[i].nombre, a.nombre, a.costo, ctx.VIGIA_MOTOR.horas[a.id], a.aporte, a.merma, a.dias]);
  formula(inputs, 'K'+r, '=IF(AND($H$5=1,I'+m+'=1,COUNT(C'+r+':D'+r+',F'+r+':G'+r+')=4,MIN(C'+r+':D'+r+',F'+r+':G'+r+')>=0,F'+r+'<=1),1,0)');
  formula(inputs, 'I'+r, '=IF(K'+r+'=1,MIN(1,E'+m+'+$D$5*G'+m+'+$F$5*H'+m+'),"")');
  formula(inputs, 'J'+r, '=IF(K'+r+'=1,MIN(1,E'+m+'+$D$5*F'+r+'+$F$5*G'+r+'),"")');
  formula(inputs, 'H'+r, '=IF(K'+r+'=1,ROUND(B'+m+'*F'+m+'*D'+m+'*(I'+r+'-J'+r+'),2),"")');
});
input(inputs, 'C20:D20'); input(inputs, 'F20:G20'); input(inputs, 'C21:G21');
inputs.getRange('I20:J21').setNumberFormat(percent);
for (const col of ['C','E','H']) inputs.getRange(col+'20:'+col+'21').setNumberFormat(soles);
inputs.getRange('F20:F21').setNumberFormat(percent);
line(inputs, 'A23:I23', '¹ Pérdida crediticia evitada = saldo × parte irrecuperable × probabilidad local × reducción del impago en el evento. La reducción depende de la merma y los días de cierre.', 34);
line(inputs, 'A24:J24', 'El impago durante una inundación suma impago base, efecto de la merma y efecto de los días de cierre, con un máximo de 100 %. La eficacia de las medidas se simula.', 30);
line(inputs, 'A25:K25', 'Un dato obligatorio vacío o fuera de rango deja la alternativa pendiente de revisión. Cero es válido como importe explícito. El aporte firmado corresponde solo a la barrera de José Balta.', 32);
const noNegativo = {type:'decimal', operator:'greaterThanOrEqual', formula1:0};
const fraccion = {type:'decimal', operator:'between', formula1:0, formula2:1};
const binario = {type:'whole', operator:'between', formula1:0, formula2:1};
function validar(pagina, rangos, rule) {
  for (const range of rangos) pagina.dataValidations.add({range, rule});
}
validar(loans, ['D6:D'+finalClient], noNegativo);
validar(inputs, ['B5', 'B8:B11', 'H15:H16', 'C20:D21', 'E21', 'G20:G21'], noNegativo);
validar(inputs, ['D5', 'F5', 'D15:G16', 'F20:F21'], fraccion);
validar(inputs, ['C8:D11'], binario);

title(calc, 'A2:I2', 'Elegibilidad y beneficio estimado por alternativa');
line(calc, 'A3:J3', 'Una alternativa necesita ficha, tiempo y presupuesto. La carta del proveedor reduce el gasto solamente si se admite su aporte en el escenario.', 30);
row(calc, 5, ['Escenario', 'Mercado', 'Saldo', 'Precio total', 'Aporte admitido', 'Costo Caja', 'Horas de acción', 'Horas disponibles', 'Ficha (1/0)', 'Elegible (1/0)', 'Pérdida evitada', 'Neto Caja', 'Estado', 'Saldo para ordenar', 'Neto para ordenar', 'Datos válidos (1/0)']);
header(calc, 'A5:P5');
caso.escenarios.forEach((sc, i) => {
  const sr = 8+i;
  markets.forEach((m, j) => {
    const r = 6+i*2+j, ar = 20+j, mr = 15+j;
    const condiciones = ['Supuestos!K'+ar+'=1','ISNUMBER(Supuestos!$B$5)','Supuestos!$B$5>=0','ISNUMBER(Supuestos!B'+sr+')','Supuestos!B'+sr+'>=0'];
    if (j===1) condiciones.push('COUNT(Supuestos!C'+sr+':D'+sr+')=2','OR(Supuestos!C'+sr+'=0,Supuestos!C'+sr+'=1)','OR(Supuestos!D'+sr+'=0,Supuestos!D'+sr+'=1)','OR(Supuestos!C'+sr+'=0,AND(ISNUMBER(Supuestos!E'+ar+'),Supuestos!E'+ar+'>=0))');
    const formulas = [
      '=Supuestos!A'+sr, '=Supuestos!A'+mr, '=Supuestos!B'+mr, '=IF(P'+r+'=1,ROUND(Supuestos!C'+ar+',2),"")',
      j===0?'=0':'=IF(P'+r+'=0,"",IF(Supuestos!C'+sr+'=1,ROUND(MIN(D'+r+',Supuestos!E'+ar+'),2),0))', '=IF(P'+r+'=1,ROUND(D'+r+'-E'+r+',2),"")',
      '=IF(P'+r+'=1,Supuestos!D'+ar+',"")', '=Supuestos!B'+sr, j===0?'=1':'=Supuestos!D'+sr,
      '=IF(AND(P'+r+'=1,I'+r+'=1,G'+r+'<=H'+r+',F'+r+'<=Supuestos!$B$5),1,0)',
      '=IF(P'+r+'=1,Supuestos!H'+ar+',"")', '=IF(P'+r+'=1,ROUND(K'+r+'-F'+r+',2),"")',
      '=IF(P'+r+'=0,"Revisar datos incompletos o fuera de rango",IF(J'+r+'=0,TRIM(IF(I'+r+'<>1,"Ficha pendiente. ","")&IF(G'+r+'>H'+r+',"Fuera de plazo. ","")&IF(F'+r+'>Supuestos!$B$5,"Excede presupuesto.","")),IF(L'+r+'<=0,"Viable con neto no positivo","Viable con neto positivo")))',
      '=IF(J'+r+'=1,C'+r+',-1)', '=IF(AND(J'+r+'=1,L'+r+'>0),L'+r+',-1)',
      '=IF(AND('+condiciones.join(',')+'),1,0)',
    ];
    calc.getRange('A'+r+':P'+r).formulas = [formulas];
  });
});
calc.getRange('C6:F13').setNumberFormat(soles); calc.getRange('K6:L13').setNumberFormat(soles);
calc.getRange('M6:M13').format.wrapText=true; calc.getRange('A6:O13').format.rowHeight=32;
row(calc, 16, ['Escenario', 'Fila · mayor saldo', 'Fila · neto positivo']);
header(calc, 'A16:C16');
caso.escenarios.forEach((sc, i) => {
  const r=17+i, first=6+2*i, second=first+1;
  formula(calc,'A'+r,'=Supuestos!A'+(8+i));
  formula(calc,'B'+r,'=IF(MAX(N'+first+':N'+second+')<0,0,IF(N'+first+'>=N'+second+','+first+','+second+'))');
  formula(calc,'C'+r,'=IF(MAX(O'+first+':O'+second+')<0,0,IF(O'+first+'>O'+second+','+first+',IF(O'+second+'>O'+first+','+second+',IF(F'+first+'<=F'+second+','+first+','+second+'))))');
});
line(calc,'A22:J22','Cero indica reservar fondos. Las filas elegidas apuntan a las alternativas de arriba. Los criterios excluidos reciben −1 solo para ordenar.',30);
calc.freezePanes.freezeRows(5);

title(summary, 'A2:H2', 'Chiclayo · Excel frente a Vigía');
line(summary, 'A3:H3','Aviso 103 del SENAMHI · ensayo retrospectivo al 2 de abril de 2025, 00:00 en Perú. Se evalúan dos mercados con préstamos y ofertas simulados.',32);
line(summary, 'A5:H5','¿Dónde evaluar una medida preventiva? Solo se puede escoger una por escenario. La alternativa es reservar fondos.',28);
row(summary, 7, ['Escenario de ensayo', 'Excel por saldo', 'Gasto Caja', 'Neto Caja', 'Excel completo / Vigía', 'Gasto Caja', 'Neto Caja', 'Diferencia neta']);
header(summary, 'A7:H7');
caso.escenarios.forEach((_,i)=>{
  const r=8+i, winner=17+i;
  formula(summary,'A'+r,"='Cálculo'!A"+winner);
  for (const [src,plan,cost,net] of [['B','B','C','D'],['C','E','F','G']]) {
    const pick="'Cálculo'!"+src+winner;
    for(const [out,column,defaultVal] of [[plan,'B','"'+reserve+'"'],[cost,'F','0'],[net,'L','0']]){
      formula(summary,out+r,'=IF('+pick+'=0,'+defaultVal+',INDEX(\'Cálculo\'!$'+column+'$6:$'+column+'$13,'+pick+'-5))');
    }
  }
  formula(summary,'H'+r,'=ROUND(G'+r+'-D'+r+',2)');
});
for(const col of ['C','D','F','G','H']) summary.getRange(col+'8:'+col+'11').setNumberFormat(soles);
summary.getRange('A8:H11').format.wrapText=true;
summary.getRange('A8:H11').format.rowHeight=34;
summary.getRange('E8:H11').format.fill=colors.surface;
line(summary,'A13:H13','Excel por saldo es una regla hipotética: atiende el mercado viable con mayor saldo incluso cuando el beneficio neto estimado es negativo. La operación real de la Caja está por contrastar.',36);
line(summary,'A14:H14','La revisión completa compara las mismas opciones y reserva si ninguna tiene beneficio neto positivo. Excel puede reproducir esa decisión usando los mismos datos y criterios.',35);
line(summary,'A15:H15','Cada nombre representa una única medida: elevar mercadería en estantes en el Modelo o colocar una barrera modular en José Balta. Los montos son estimaciones de la simulación.',33);
line(summary,'A17:H17','Para probarlo, cambia los plazos, carta, ficha o presupuesto en Supuestos. Revisa las exclusiones en Cálculo. La consulta histórica y las fichas simuladas están identificadas en Episodio.',36);
line(summary,'A19:H19','Validación con personas · pendiente',26);
summary.getRange('A19:H19').format.font={name:'Roboto',size:13,bold:true,color:colors.brand};
line(summary,'A20:H20','Para medir el trabajo humano, entrega el mismo expediente a cada revisor. Anota tiempo, elección y motivo antes de revelar los resultados. Registra si ya conocía el caso.',37);
row(summary,22,['Método','Escenario','Revisor','Minutos','Mercado elegido','Dudas o incidencias']);
header(summary,'A22:F22');
row(summary,23,['Excel manual']);row(summary,24,['Vigía']);
input(summary,'B23:F24');
summary.freezePanes.freezeRows(7);
summary.tabColor='#FF0901';

title(refs,'A2:F2','Aviso y fuentes del episodio');
line(refs,'A3:F3','Corte simulado al 2 de abril, 00:00. El aviso rigió del 3 de abril, 00:00 al 4 de abril, 23:59 de 2025. El cuarto escenario verifica qué ocurre al quedar solo 23 horas.',32);
let refRow=5;
for(const source of caso.fuentes){
  line(refs,'A'+refRow+':F'+refRow,(source.posterior?'Después del corte · ':'')+source.nombre+' · '+source.uso,48);
  refs.getRange('A'+refRow+':F'+refRow).format.fill=colors.surface;
  line(refs,'A'+(refRow+1)+':F'+(refRow+1),source.url,42);
  refRow+=3;
}
line(refs,'A'+refRow+':F'+refRow,'Cartera y medidas proceden del ejercicio simulado de Vigía. La ventana de decisión, las fichas y las cartas son supuestos de prueba.',34);

book.recalculate();
const value=(s,a)=>s.getRange(a).values[0][0];
assertEqual(value(inputs,'B15'),150000,'Saldo Modelo'); assertEqual(value(inputs,'B16'),130000,'Saldo Balta');
const expected=[[-75,0],[-75,0],[-75,480],[-75,0]];
for(const [i,[simple,complete]] of expected.entries()){
  assertEqual(value(summary,'D'+(8+i)),simple,'Mayor saldo '+i);
  assertEqual(value(summary,'G'+(8+i)),complete,'Revisión completa '+i);
}
write(inputs,'B5',899); book.recalculate();
assertEqual(value(summary,'B8'),reserve,'Sin presupuesto'); assertEqual(value(summary,'G10'),480,'Aporte vigente');
write(inputs,'B5',caso.presupuesto); book.recalculate();
write(inputs,'E21',620); book.recalculate();
assertEqual(value(calc,'J11'),1,'Barrera elegible en equilibrio');
assertEqual(value(calc,'F11'),780,'Costo en equilibrio');
assertEqual(value(calc,'L11'),0,'Neto en equilibrio');
assertEqual(value(summary,'E10'),reserve,'Reserva al empatar con no intervenir');
write(inputs,'E21',620.01); book.recalculate();
assertEqual(value(summary,'G10'),0.01,'Beneficio de un céntimo');
write(inputs,'E21',measures[1].aporte); book.recalculate();
assertEqual(value(summary,'H10'),555,'Diferencia restaurada');
for (const [page, cell, original, altered, name] of [
  [inputs,'C21',measures[1].costo,null,'Precio ausente'],
  [inputs,'D21',ctx.VIGIA_MOTOR.horas.barrera,null,'Horas ausentes'],
  [inputs,'D16',markets[1].q,2.5,'Probabilidad local mayor que 100 %'],
  [inputs,'C10',1,3,'Carta sin estado válido'],
  [inputs,'E21',measures[1].aporte,null,'Carta firme sin importe'],
  [loans,'D'+finalClient,markets[1].clientes.at(-1).saldo,null,'Saldo de crédito ausente']
]) {
  write(page,cell,altered);
  book.recalculate();
  assertEqual(value(calc,'J11'),0,name);
  assertEqual(value(summary,'E10'),reserve,name+' requiere revisión');
  assertEqual(value(calc,'M11'),'Revisar datos incompletos o fuera de rango',name+' explicado');
  write(page,cell,original);
  book.recalculate();
}
assertEqual(value(summary,'G10'),480,'Caso restaurado después de ensayar datos inválidos');
for(const [i,source] of caso.fuentes.entries()) assertEqual(value(refs,'A'+(6+3*i)),source.url,'Fuente en Episodio '+i);
const inspection=await book.inspect({kind:'table',range:'Decisión!A7:H11',include:'values,formulas',tableMaxRows:5,tableMaxCols:8});
console.log(inspection.ndjson);
const errors=await book.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},summary:'Errores'});
console.log(errors.ndjson);
if (process.argv.includes('--solo-comprobar')) process.exit(0);
const qa=process.argv[2];
if(qa){
  await fs.mkdir(qa,{recursive:true});
  for(const [s,range] of [[summary,'A1:H17'],[calc,'A4:M13'],[inputs,'A1:J24'],[loans,'A1:D20'],[refs,'A1:F'+refRow]]){
    const pic=await book.render({sheetName:s.name,range,scale:1,format:'png'});
    await fs.writeFile(path.join(qa,s.name+'.png'),new Uint8Array(await pic.arrayBuffer()));
  }
}
const out=await SpreadsheetFile.exportXlsx(book);
const workbookPath=path.join(root,'docs','Comparacion_Chiclayo.xlsx');
await out.save(workbookPath);
await fs.rm(workbookPath+'.inspect.ndjson',{force:true});
