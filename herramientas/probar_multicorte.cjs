const {test} = require('node:test');
const assert = require('node:assert/strict');
const data = require('../demo_viru/dist/multicorte-datos.js');
const m = require('../demo_viru/dist/multicorte-motor.js');
const originalReader = require('../demo_viru/dist/lector-partes.js');
const ref = require('./oraculo_simultaneo.cjs');

const facts = {
  '2017': {eligible:'ABCD',old:38,max:42,sequence:'DBC',delayed:30},
  '2023': {eligible:'ABCDH',old:46,max:50,sequence:'HCD',delayed:34}
};
for (const episode of data.episodes) {
  const f=facts[episode.id];
  test(episode.id+' • turno, elegibilidad y comparaciones ciegas', () => {
    assert.equal(episode.roads.length,4);
    assert.equal(new Set(episode.groups.map(g=>g.market)).size,6);
    assert.equal(episode.groups.length,8);
    const labeled=episode.groups.map(g=>({id:g.id,deadline:g.deadline,businesses:g.businesses,
      eligible:f.eligible.includes(g.id)}));
    const oracle=ref.resolverTurno({start:episode.start,duration:12,slots:3,groups:labeled});
    const best=m.best(episode);
    assert.equal(best.count,f.max);
    assert.deepEqual(best.sequence,oracle.sequence);
    assert.deepEqual(best.covered,oracle.covered);
    assert.equal(best.sequence.join(''),f.sequence);
    assert.equal(m.legacy(episode).count,f.old);
    assert.equal(m.best(episode,12).count,f.delayed);
    for (const agent of episode.blind) {
      assert.deepEqual(m.reactive(episode,agent.sequence).covered,best.covered);
    }
    for (const g of episode.groups)
      assert.equal(m.eligibility(episode,g).eligible,f.eligible.includes(g.id));
    assert.ok(m.reactive(episode,['E']).count===0,'Una segunda empresa que usa un tramo bloqueado no da respaldo.');
    assert.throws(()=>m.reactive(episode,['A','A']));
  });
  test(episode.id+' • el lector preexistente no cubre códigos nacionales de esta edición', () => {
    for (const road of episode.roads) {
      const text=road.code+' '+road.place+': tránsito interrumpido. '+road.note;
      assert.equal(originalReader.read(text).canApply,false);
    }
  });
}
test('Cartera preventiva ante cortes simultáneos, costos y recursos indivisibles', () => {
  const expected=m.prevention().optimal;
  assert.deepEqual(expected.ids,['almacen','vecinos']);
  assert.equal(expected.worst,18);
  assert.deepEqual(expected.counts,{uno:24,abril17:18,abril23:24});
  assert.equal(m.prevention().base.worst,0);
  assert.equal(m.prevention({selected:['camion']}).manual.worst,0);
  assert.ok(!m.prevention({budget:3000,selected:['almacen','cupo']}).manual.valid);
  assert.ok(!m.prevention({budget:600,selected:['almacen']}).manual.valid);
  assert.deepEqual(m.prevention({capacity:0}).optimal.ids,['vecinos']);
  assert.equal(m.prevention({capacity:0}).optimal.worst,6);
  assert.equal(m.prevention({capacity:0}).optimal.cost,600);
  assert.equal(m.prevention({capacity:6,selected:['cupo','vecinos']}).manual.worst,12);
  assert.equal(m.prevention({capacity:7,selected:['cupo','vecinos']}).manual.worst,12, 'Una plaza nominada dos veces cuenta una vez.');
});
test('Presupuestos y capacidad: contraste del plan con enumeración independiente', () => {
  const ids=(p,n,first=1)=>Array.from({length:n},(_,i)=>p+(first+i));
  const all=[...ids('T',14),...ids('P',10)];
  const scenarios=[{id:'uno',base:all},{id:'abril17',base:[]},{id:'abril23',base:all}];
  for (let capacity=0; capacity<=12; capacity++) {
    const specs=[['camion',600,[]],['vecinos',600,[...ids('T',2,13),...ids('P',4,7)]]];
    if (capacity) {
      specs.push(['almacen',1200,[...ids('T',8),...ids('P',4)].slice(0,capacity),'bodega']);
      specs.push(['cupo',900,ids('P',Math.min(capacity,7)),'bodega']);
    }
    const measures=specs.map(([id,cost,addresses,resource])=>({id,cost,resource,coverage:{abril17:addresses}}));
    for (const budget of [0,599,600,899,900,1199,1200,1499,1500,1799,1800,2100,3000]) {
      const reference=ref.resolverCartera({scenarios,measures,budget});
      const answer=m.prevention({capacity,budget}).optimal;
      assert.equal(answer.cost,reference.cost);
      assert.equal(answer.worst,reference.min);
      assert.deepEqual(answer.ids,reference.selected);
    }
  }
});
