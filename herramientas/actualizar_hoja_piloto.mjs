// Actualiza el libro del piloto conservando las entradas, los registros de campo y las hojas originales.
import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath, pathToFileURL} from 'node:url';

const require = createRequire(import.meta.url);
const {FileBlob, SpreadsheetFile} = await import(pathToFileURL(require.resolve('@oai/artifact-tool')));
const archivo = fileURLToPath(new URL('../docs/Viru_piloto_48h.xlsx', import.meta.url));
const libro = await SpreadsheetFile.importXlsx(await FileBlob.load(archivo));
const estilos = [
  ['Inicio', 'A1:D20', ['A3:D3','A7:D7','A13:D13','A18:D18'], []],
  ['Comité', 'A1:E24', ['A7:E7','A14:E14','A18:E18'], ['B4:B5','B15:B16']],
  ['Medidas', 'A1:D36', ['A4:D4','A25:D25'], ['B5:D23']],
  ['Combinaciones', 'A1:I36', ['A4:I4'], []],
  ['Pedidos', 'A1:K105', ['A4:K4','A97:C97'], ['B5:F94','H5:K94']],
  ['Campo', 'A1:H21', ['A4:D4','A12:H12','A13:H13'], ['A14:H18']]
];
const marco = (hoja, celda, valor) => { hoja.getRange(celda).values = [[valor]]; };
const formula = (hoja, celda, texto) => { hoja.getRange(celda).formulas = [['=' + texto]]; };
const obtener = nombre => libro.worksheets.getItem(nombre);
const soles = '"S/ "#,##0.00;[Red]("S/ "#,##0.00);"S/ "0.00';
for (const [nombre, area, cabeceras, entradas] of estilos) {
  const hoja = obtener(nombre);
  const base = hoja.getRange(area);
  base.format.fill = '#FFFFFF';
  base.format.font = {name:'Roboto', size:11, color:'#252321'};
  hoja.showGridLines = false;
  hoja.tabColor = nombre === 'Inicio' ? '#FF0901' : '#AA1E18';
  const ultima = area.split(':')[1].replace(/[0-9]/g, '');
  const titulo = hoja.getRange('A1:' + ultima + '1');
  titulo.format.fill = '#FFC200';
  titulo.format.font = {name:'Roboto', size:16, bold:true, color:'#252321'};
  for (const cabecera of cabeceras) {
    const rango = hoja.getRange(cabecera);
    rango.format.fill = '#AA1E18';
    rango.format.font = {name:'Roboto', size:11, bold:true, color:'#FFFFFF'};
  }
  for (const entrada of entradas) hoja.getRange(entrada).format.fill = '#FFF1C2';
}

const inicio = obtener('Inicio'), comite = obtener('Comité');
const medidas = obtener('Medidas'), planes = obtener('Combinaciones');
marco(inicio,'A1','Vigía   /   Simulador de campaña en tres mercados');
marco(inicio,'B8','Edita el presupuesto y las horas en las celdas amarillas. Las filas 8 a 11 muestran el plan, el gasto y el neto por escenario. La proyección de campaña comienza en la fila 14.');
marco(inicio,'B9','Cambia un supuesto amarillo, como el precio del almacén en B15. Las filas 26 y 27 muestran la pérdida estimada sin y con la medida. La fila 32 revisa los datos esenciales.');
marco(comite,'A2','Propuesta del equipo Vigía para la Cajathón. Edita las celdas amarillas. Este libro compara las tres medidas destacadas y sus combinaciones. La demo web permite explorar nueve alternativas.');
marco(medidas,'A32','Datos básicos de la medida');
medidas.getRange('A32:D32').format.fill = '#F6F3F0';
medidas.getRange('A32:D32').format.rowHeight = 36;
marco(planes,'I4','Mejor fila hasta aquí');
planes.getRange('I:I').format.columnWidth = 23;
marco(planes,'A2','Se elige un plan con datos completos, dentro de presupuesto y plazo. A igual beneficio neto en céntimos se prefiere el menor gasto. Siempre se puede esperar.');
const datoValido = (col, fila) => 'ISNUMBER(' + col + fila + ')';
for (const col of 'BCD') {
  const tasas = [8,9,10,11,12];
  const verificaciones = ['COUNT('+col+'7:'+col+'16)=10', 'MIN('+col+'7:'+col+'16)>=0',
    ...tasas.map(fila => col + fila + '<=1'), col+'16>0'];
  formula(medidas,col+'32','IF(AND('+verificaciones.join(',')+'),"Listo","Revisar datos")');
}
for (let escenario = 0; escenario < 4; escenario++) {
  const inicioFila = 5 + escenario * 8, finFila = inicioFila + 7;
  const compras = escenario % 2 === 1, aporte = escenario >= 2;
  const presupuesto = "'Comité'!$B$4", plazo = "'Comité'!$B$5";
  const recursos = 'AND(ISNUMBER('+presupuesto+'),'+presupuesto+'>=0,ISNUMBER('+plazo+'),'+plazo+'>=0)';
  for (let mascara = 0; mascara < 8; mascara++) {
    const n = inicioFila + mascara;
    if (mascara === 0) {
      formula(planes,'I'+n,String(n));
      continue;
    }
    const comprobaciones = [];
    for (let i = 0; i < 3; i++) {
      if (!(mascara & (1<<i))) continue;
      const c = 'Medidas!' + 'BCD'[i];
      comprobaciones.push(c+'32="Listo"');
      if (compras) comprobaciones.push('COUNT('+c+'17:'+c.replace('Medidas!','')+'20)=4',
        c+'17>=0',c+'18>=0',c+'18<=1',c+'19>=0',c+'19<=12',c+'20>=-1',c+'20<=1');
      if (aporte) comprobaciones.push(datoValido(c,21),c+'21>=0');
    }
    formula(planes,'G'+n,'IF(AND('+comprobaciones.join(',')+'),ROUND(C'+n+'+D'+n+'-E'+n+',2),"")');
    formula(planes,'H'+n,'IF(ISNUMBER(G'+n+'),IF(AND('+recursos+',E'+n+'<='+presupuesto+',F'+n+'<='+plazo+'),G'+n+',""),"")');
    const previa = 'I'+(n-1);
    const netoAnterior = 'INDEX(H$'+inicioFila+':H$'+finFila+','+previa+'-'+(inicioFila-1)+')';
    const gastoAnterior = 'INDEX(E$'+inicioFila+':E$'+finFila+','+previa+'-'+(inicioFila-1)+')';
    formula(planes,'I'+n,'IF(ISNUMBER(H'+n+'),IF(OR(H'+n+'>'+netoAnterior+',AND(H'+n+'='+netoAnterior+',E'+n+'<'+gastoAnterior+')),'+n+','+previa+'),'+previa+')');
  }
  const salida = 8 + escenario;
  for (const [destino, fuente] of [['B','B'],['C','E'],['D','G']]) {
    const valor = 'INDEX(Combinaciones!'+fuente+inicioFila+':'+fuente+finFila+',Combinaciones!I'+finFila+'-'+(inicioFila-1)+')';
    const pendiente = destino === 'B' ? '"Revisar presupuesto o plazo"' : '""';
    formula(comite,destino+salida,'IF('+recursos+','+valor+','+pendiente+')');
  }
}
comite.getRange('C8:D11').setNumberFormat(soles);
planes.getRange('G5:H36').setNumberFormat(soles);
libro.recalculate();

if (process.argv.includes('--comprobar')) {
  const esperar = (rango, esperado) => {
    const resultado = comite.getRange(rango).values.flat();
    if (JSON.stringify(resultado) !== JSON.stringify(esperado)) {
      throw Error(rango + ': se obtuvo ' + JSON.stringify(resultado));
    }
  };
  esperar('D8:D11',[150,525,480,1005]);
  const probar = (hoja,celda,temporal,salida,esperado) => {
    const original = hoja.getRange(celda).values[0][0];
    marco(hoja,celda,temporal);
    libro.recalculate();
    esperar(salida,esperado);
    marco(hoja,celda,original);
    libro.recalculate();
  };
  probar(medidas,'B15',null,'B8',['Esperar']);
  probar(medidas,'B8',2.5,'B8',['Esperar']);
  probar(medidas,'D16',null,'B10',['Virú · almacén']);
  probar(comite,'B4',null,'B8',['Revisar presupuesto o plazo']);
  probar(comite,'B5',6,'D8',[0]);
  esperar('D8:D11',[150,525,480,1005]);
  console.log('Piloto: 4 planes y 5 controles verificados.');
}

const vista = process.argv[2];
if (vista && !vista.startsWith('--')) {
  await fs.mkdir(vista,{recursive:true});
  for (const [nombre, rango] of [['Inicio','A1:D19'],['Comité','A1:E23'],['Medidas','A24:D33'],
    ['Combinaciones','A1:I12'],['Pedidos','A1:K7'],['Campo','A1:H14']]) {
    const imagen = await libro.render({sheetName:nombre, range:rango, scale:.85, format:'png'});
    await fs.writeFile(path.join(vista,'piloto-'+nombre+'.png'), new Uint8Array(await imagen.arrayBuffer()));
  }
}
const resultado = await SpreadsheetFile.exportXlsx(libro);
await resultado.save(archivo);
await fs.rm(archivo + '.inspect.ndjson',{force:true});
