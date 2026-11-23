/* Referencia exhaustiva para casos pequeños, independiente del motor de la demo.
 * Ejecutar con Node sin paquetes. Los negocios se identifican con códigos sintéticos.
 * También se puede cargar en el navegador como VigiaOraculo.
 */
(function (global, build) {
  const api = build();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else global.VigiaOraculo = api;
})(globalThis, () => {
  'use strict';

  function integer(value, name, minimum = 0) {
    if (!Number.isSafeInteger(value) || value < minimum) {
      throw new TypeError(name + ' debe ser un entero mayor o igual que ' + minimum);
    }
  }

  function ids(values, name) {
    if (!Array.isArray(values) || values.some(id => typeof id !== 'string' || !id.trim())) {
      throw new TypeError(name + ' requiere una lista de identificadores');
    }
  }

  function uniqueRows(rows, name) {
    if (!Array.isArray(rows)) throw new TypeError(name + ' requiere una lista');
    const keys = rows.map(row => row?.id);
    ids(keys, name);
    if (new Set(keys).size !== keys.length) throw new TypeError(name + ' contiene identificadores repetidos');
  }

  // Orden de códigos independiente del idioma del navegador; una secuencia prefijo gana el empate.
  function compareCodes(left, right) {
    for (let i = 0; i < Math.min(left.length, right.length); i++) {
      if (left[i] !== right[i]) return left[i] < right[i] ? -1 : 1;
    }
    return left.length - right.length;
  }

  function resolverTurno({start, duration, slots, groups}) {
    integer(start, 'Inicio');
    integer(duration, 'Duración', 1);
    integer(slots, 'Cupos');
    uniqueRows(groups, 'Grupos');
    for (const group of groups) {
      integer(group.deadline, 'Vencimiento de ' + group.id);
      ids(group.businesses, 'Negocios de ' + group.id);
      if (typeof group.eligible !== 'boolean') throw new TypeError('Se requiere elegibilidad explícita para ' + group.id);
    }
    const confirmed = groups.filter(group => group.eligible);
    let best = {sequence: [], covered: [], count: 0, finish: start, visits: []};

    // Todas las alternativas ya están disponibles en start. En esas condiciones esperar no mejora ningún plazo.
    function enumerate(visits, finish, covered) {
      const sequence = visits.map(v => v.id);
      if (covered.size > best.count || (covered.size === best.count && compareCodes(sequence, best.sequence) < 0)) {
        best = {sequence, covered: [...covered].sort(), count: covered.size, finish, visits};
      }
      if (visits.length >= slots) return;
      const nextFinish = finish + duration;
      for (const group of confirmed) {
        // El caso define el vencimiento inclusivo; el tiempo de la gestión ya está descontado en nextFinish.
        if (sequence.includes(group.id) || nextFinish > group.deadline) continue;
        enumerate([...visits, {id: group.id, finish: nextFinish}], nextFinish, new Set([...covered, ...group.businesses]));
      }
    }
    enumerate([], start, new Set());
    return best;
  }

  function resolverCartera({budget, scenarios, measures}) {
    integer(budget, 'Presupuesto');
    uniqueRows(scenarios, 'Escenarios');
    uniqueRows(measures, 'Medidas');
    if (!scenarios.length) throw new TypeError('Se requiere al menos un escenario de interrupción');
    const scenarioIds = new Set(scenarios.map(s => s.id));
    for (const s of scenarios) ids(s.base, 'Cobertura de partida en ' + s.id);
    for (const m of measures) {
      integer(m.cost, 'Costo de ' + m.id);
      if (!m.coverage || typeof m.coverage !== 'object' || Array.isArray(m.coverage)) throw new TypeError('Cobertura inválida en ' + m.id);
      if (m.resource != null) ids([m.resource], 'Recurso indivisible de ' + m.id);
      for (const [key, values] of Object.entries(m.coverage)) {
        if (!scenarioIds.has(key)) throw new RangeError('Escenario desconocido en ' + m.id + ': ' + key);
        ids(values, 'Cobertura de ' + m.id + ' en ' + key);
      }
    }
    let best = null;

    function evaluate(selected, cost) {
      const counts = Object.create(null);
      const coverage = Object.create(null);
      for (const scenario of scenarios) {
        const unique = new Set(scenario.base);
        for (const measure of selected) {
          for (const business of measure.coverage[scenario.id] || []) unique.add(business);
        }
        coverage[scenario.id] = [...unique].sort();
        counts[scenario.id] = unique.size;
      }
      const min = Math.min(...Object.values(counts));
      const chosen = selected.map(m => m.id).sort();
      if (!best || min > best.min || (min === best.min && (cost < best.cost ||
          (cost === best.cost && compareCodes(chosen, best.selected) < 0)))) {
        best = {selected: chosen, cost, min, coverage, counts};
      }
    }

    // Los paquetes ya se dimensionaron. La misma reserva indivisible solo puede comprometerse una vez.
    function enumerate(next, selected, cost, resources) {
      evaluate(selected, cost);
      for (let i = next; i < measures.length; i++) {
        const m = measures[i];
        if (m.cost > budget - cost || (m.resource != null && resources.has(m.resource))) continue;
        const consumed = new Set(resources);
        if (m.resource != null) consumed.add(m.resource);
        enumerate(i + 1, [...selected, m], cost + m.cost, consumed);
      }
    }
    enumerate(0, [], 0, new Set());
    return best;
  }

  return {resolverTurno, resolverCartera};
});

if (typeof module === 'object' && module.exports && require.main === module) {
  const {resolverTurno, resolverCartera} = module.exports;
  const [mode, file] = process.argv.slice(2);
  if (mode === '--autoprueba') {
    const assert = require('node:assert/strict');
    const turno = resolverTurno({start: 600, duration: 12, slots: 3, groups: [
      {id: 'A', businesses: ['x','y'], deadline: 612, eligible: true},
      {id: 'B', businesses: ['y','z'], deadline: 624, eligible: true},
      {id: 'C', businesses: ['w'], deadline: 623, eligible: true},
      {id: 'D', businesses: ['t','v'], deadline: 640, eligible: false}
    ]});
    assert.deepEqual(turno.sequence, ['A','B']);
    assert.deepEqual(turno.covered, ['x','y','z']);
    assert.equal(turno.visits[1].finish, 624);
    const portfolio = {budget: 6, scenarios: [{id:'corte',base:['x']},{id:'doble',base:[]}], measures: [
      {id:'A',cost:3,resource:'almacén',coverage:{corte:['x','y'],doble:['x']}},
      {id:'B',cost:3,resource:'almacén',coverage:{corte:['z'],doble:['y','z']}},
      {id:'C',cost:3,coverage:{corte:['w'],doble:['w']}}
    ]};
    const plan = resolverCartera(portfolio);
    assert.deepEqual(plan.selected, ['B','C']);
    assert.deepEqual(plan.coverage.corte, ['w','x','z']);
    assert.equal(plan.min, 3);
    assert.equal(resolverCartera({...portfolio,measures:portfolio.measures.slice(0,2)}).min, 2);
    assert.equal(resolverCartera({...portfolio,budget:0}).cost, 0);
    console.log('Verificadas deduplicación, elegibilidad, plazos inclusivos, reserva, recursos y peor escenario.');
  } else if (['turno','cartera'].includes(mode) && file) {
    const fs = require('node:fs');
    const input = JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
    const output = mode === 'turno' ? resolverTurno(input) : resolverCartera(input);
    console.log(JSON.stringify(output, null, 2));
  } else {
    console.error('Uso: node herramientas/oraculo_simultaneo.cjs --autoprueba | turno archivo.json | cartera archivo.json');
    process.exitCode = 2;
  }
}
