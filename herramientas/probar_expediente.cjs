// Ejecutar con «node herramientas/probar_expediente.cjs». No requiere instalar dependencias.
const assert = require('node:assert/strict');
const {test} = require('node:test');
const risk = require('../demo_viru/dist/vigia-decision.js');
const reader = require('../demo_viru/dist/lector-partes.js');
const sets = require('./casos_lector.json');

const expected = {
  base: 'G1', salio: 'G2', stock: 'G2', 'misma-via': 'G2', avisado: 'G2',
  tarde: 'none', reapertura: 'none', conflicto: 'none'
};
test('Una verificación por escenario, con el mismo expediente para ambas lecturas', () => {
  assert.deepEqual(Object.keys(expected).sort(), risk.scenarios.map(s => s.id).sort());
  for (const [scenario, group] of Object.entries(expected)) {
    const result = risk.evaluate(scenario);
    assert.equal(result.priority?.id || 'none', group);
    assert.equal(result.capacity, 1);
    for (const row of result.ranked) {
      assert.ok(row.evidence.every(id => result.documents.some(d => d.id === id)), row.name);
      if (row.status === 'eligible') assert.ok(row.slack > 0);
    }
    for (const userChoice of [...risk.groups.map(g => g.id), 'none']) {
      assert.equal(risk.compare(scenario,userChoice).correct, userChoice === group);
    }
  }
});
test('Dos pedidos distintos comparten el tramo. El despacho retira solo una oportunidad', () => {
  const before = risk.evaluate();
  const after = risk.evaluate('salio');
  assert.equal(before.priority.slack, 20);
  assert.equal(after.priority.slack, 40);
  assert.deepEqual(after.priority.chain, ['G2', 'Depósito Unión', 'Central Norte', 'T-01']);
  assert.deepEqual([before.exposedCount, after.exposedCount], [14,14]);
  assert.equal(after.ranked.find(g => g.id === 'G1').status, 'dispatched');
  assert.notEqual(after.ranked.find(g => g.id === 'G3').exposure,'confirmed');
  assert.notEqual(after.ranked.find(g => g.id === 'G4').exposure,'confirmed');
});
test('Un buen analista puede empatar en todos los casos; omisiones y alternativas viables se distinguen', () => {
  assert.deepEqual(risk.compareDependencies(['G1']).missed,['G2']);
  assert.ok(risk.compareDependencies(['G1','G2']).correct);
  assert.deepEqual(risk.compareDependencies(['G1','G2','G3']).extra, ['G3']);
  assert.equal(risk.compare('base','G2').analystGroup.status,'eligible');
});
test('El lector aplica reapertura y ambigüedad a un expediente con pedido ya despachado', () => {
  for (const [kind,state] of Object.entries({open:'open',closed:'closed',partial:'unverified'})) {
    const parsed = reader.read(reader.examples[kind]);
    assert.equal(parsed.canApply,true);
    assert.equal(parsed.roadState,state, kind);
    const result = risk.evaluate('salio',{roadState:state,text:parsed.quote});
    assert.equal(result.priority?.id || 'none', state === 'closed' ? 'G2' : 'none');
    assert.ok(result.documents.some(d => d.text === parsed.quote));
    assert.equal(risk.compare('salio',result.priority?.id || 'none',{roadState:state,text:parsed.quote}).correct,true);
  }
});
test('Un parte anterior o futuro nunca revierte por sí solo el estado vigente', () => {
  const report = {roadState:'open',text:reader.examples.open,time:'09:05'};
  assert.equal(risk.evaluate('salio',report).priority.id,'G2');
  assert.equal(risk.evaluate('salio',{...report,time:'09:20'}).priority,null);
  assert.throws(() => risk.evaluate('salio',{...report,time:'10:01'}), RangeError);
});
test('El lector se abstiene ante datos fuera de su ámbito, parciales o condicionales', () => {
  for (const text of [
    '', 'En C-02 pasan los camiones en ambos sentidos.',
    'T-01 y C-02: se reabre el tránsito de carga en ambos sentidos.',
    'Ayer se reabrió el paso de carga en T-01 en ambos sentidos.',
    'T-01: gracias por el apoyo.', 'T-01: no hay información de camiones.',
    'T-01: se propone la reapertura para carga pesada en ambos sentidos.'
  ]) assert.equal(reader.read(text).canApply,false, text);
  for (const text of [
    'T-01: paso habilitado para peatones en ambos sentidos.',
    'T-01: el tránsito de camiones se reabrirá en ambos sentidos.',
    'T-01: no se ha restablecido el paso de camiones en ambos sentidos.',
    'T-01: la vía está habilitada y cerrada para carga pesada en ambos sentidos.',
    'T-01: se reanudó el tránsito para camiones en un solo sentido.',
    'T-01: está habilitado el tránsito de camiones en ambos sentidos, únicamente con permiso especial.'
  ]) assert.equal(reader.read(text).roadState,'unverified', text);
});

for (const [set, cases] of Object.entries(sets)) {
  test('Lote del jurado de IA · ' + set, () => {
    let passed = 0, observed = 0, readCorrectly = 0;
    for (const row of cases) {
      const result = reader.read(row.text);
      const state = result.roadState;
      const clearFact = row.expected === 'open' || row.expected === 'closed';
      if (clearFact) observed++;
      if (clearFact && state === row.expected && result.canApply) readCorrectly++;
      const categorical = result.canApply && (state === 'open' || state === 'closed');
      if (categorical) assert.equal(state, row.expected, row.text);
      if (row.expected === 'no-apply') passed += Number(!result.canApply);
      else if (row.expected.startsWith('no-')) passed += Number(!categorical);
      else passed += Number(row.expected === state);
    }
    console.log(set + ': ' + passed + '/' + cases.length + ' criterios; ' + readCorrectly + '/' + observed + ' estados claros reconocidos.');
    assert.equal(cases.length,14);
    assert.ok(passed >= (set === 'known' ? 13 : 12));
  });
}
