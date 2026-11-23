const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const dist = path.resolve(__dirname, '../demo_viru/dist');
const ctx = vm.createContext({});
ctx.window = ctx;
for (const name of ['datos.js', 'motor.js', 'caso-chiclayo.js', 'comparar-chiclayo.js']) {
  vm.runInContext(fs.readFileSync(path.join(dist, name), 'utf8'), ctx, {filename: name});
}
const caso = ctx.VIGIA_CHICLAYO_CASO;
const {comparar} = ctx.VIGIA_CHICLAYO;

const previstos = [
  ['base', null, 0], ['carta', null, 0], ['verificada', 'balta', 480], ['plazo', null, 0]
];
for (const [id, mercado, beneficio] of previstos) {
  const escenario = caso.escenarios.find(item => item.id === id);
  const {filas, simple, completo} = comparar(escenario);
  assert.equal(filas.reduce((n, fila) => n + fila.clientes, 0), 15);
  assert.equal(filas.reduce((n, fila) => n + fila.saldo, 0), 280000);
  assert.equal(simple.mercado, 'modelo');
  assert.equal(simple.neto, -75);
  assert.equal(completo?.mercado ?? null, mercado);
  assert.equal(completo?.neto ?? 0, beneficio);
  assert.equal(filas[0].stockEvitado, 3500);
  assert.equal(filas[1].stockEvitado, 2812.50);
}

const comprobado = caso.escenarios.find(item => item.id === 'verificada');
assert.equal(comparar(comprobado, 299.99).completo, null);
assert.equal(comparar(comprobado, 300).completo.mercado, 'balta');
const barrera = ctx.VIGIA_DATA.mercados.find(m => m.id === 'balta').medidas.find(m => m.id === 'barrera');
barrera.aporte = 620;
assert.equal(comparar(comprobado).filas[1].neto, 0);
assert.equal(comparar(comprobado).completo, null);
barrera.aporte = 620.01;
assert.equal(comparar(comprobado).completo.neto, 0.01);
console.log('4 decisiones reproducidas. Presupuesto exacto, punto de equilibrio y céntimo positivo verificados.');
