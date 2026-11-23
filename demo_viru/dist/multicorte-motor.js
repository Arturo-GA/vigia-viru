/* Ensayo de decisiones con fuentes viales reales y fichas operativas simuladas. */
(function (root, make) {
  if (typeof module === 'object' && module.exports) module.exports = make(require('./multicorte-datos.js'));
  else root.VigiaMultiMotor = make(root.VigiaMultiData);
})(globalThis, function (data) {
  'use strict';
  const minutesPerVisit = 12;
  const slots = 3;
  const clock = t => [Math.floor(t/60), t%60].map(n => String(n).padStart(2,'0')).join(':');
  function eligibility(episode, g) {
    const closed = new Set(episode.roads.map(r => r.id));
    if (!g.verified) return {eligible:false, reason:'Falta una relación comercial vigente.'};
    if (!g.primary.some(id => closed.has(id))) return {eligible:false,reason:'La ruta principal no figura afectada.'};
    if (g.dispatched) return {eligible:false,reason:'El pedido ya fue despachado.'};
    if (g.handled) return {eligible:false,reason:'El proveedor ya gestionó la opción.'};
    if (g.alternative.some(id => closed.has(id))) return {eligible:false,reason:'El segundo envío también depende de una vía interrumpida.'};
    return {eligible:true,reason:'Pedido consultable, con existencias y reposición independiente en la ficha.'};
  }
  function reactive(episode, sequence=[], delay=0) {
    if (sequence.length>slots || new Set(sequence).size!==sequence.length ||
      !Number.isInteger(delay) || delay<0) throw new RangeError('Secuencia o espera inicial inválida');
    const covered = new Set();
    const visits = sequence.map((id,index) => {
      const group = episode.groups.find(g => g.id===id);
      if (!group) throw new RangeError('Grupo desconocido');
      const finish = episode.start + delay + (index+1)*minutesPerVisit;
      const check = eligibility(episode,group);
      const valid = check.eligible && finish<=group.deadline;
      if (valid) group.businesses.forEach(b => covered.add(b));
      return {id,finish,valid,count:valid?group.businesses.length:0,
        reason:check.eligible && !valid?'Se termina después del plazo del pedido.':check.reason};
    });
    return {sequence:[...sequence],visits,count:covered.size,covered:[...covered].sort()};
  }
  function legacy(episode,delay=0) {
    const groups=episode.groups.filter(g=>eligibility(episode,g).eligible).sort((a,b)=>
      a.deadline-b.deadline || b.count-a.count || a.id.localeCompare(b.id));
    const sequence=[];
    for (const g of groups) {
      if (sequence.length===slots) break;
      const finish=episode.start+delay+minutesPerVisit*(sequence.length+1);
      if (finish<=g.deadline) sequence.push(g.id);
    }
    return reactive(episode,sequence,delay);
  }
  function best(episode,delay=0) {
    // Para cada conjunto de grupos basta retener el primer orden factible lexicográfico.
    // Visitar el mismo conjunto consume el mismo tiempo y cubre los mismos negocios.
    const candidates=episode.groups.filter(g=>eligibility(episode,g).eligible);
    let current=[[]], answer=reactive(episode,[],delay);
    for (let slot=1;slot<=slots;slot++) {
      const next=new Map();
      for (const order of current) for (const g of candidates) {
        if (order.includes(g.id) || episode.start+delay+minutesPerVisit*slot>g.deadline) continue;
        const seq=[...order,g.id], key=[...seq].sort().join('|');
        if (!next.has(key) || seq.join('|')<next.get(key).join('|')) next.set(key,seq);
      }
      current=[...next.values()];
      for (const seq of current) {
        const trial=reactive(episode,seq,delay);
        if (trial.count>answer.count || (trial.count===answer.count && seq.join('|')<answer.sequence.join('|'))) answer=trial;
      }
    }
    return answer;
  }
  function planFor(ids,budget,capacity) {
    const measures=ids.map(id=>data.plan.measures.find(m=>m.id===id));
    if (measures.some(m=>!m) || new Set(ids).size!==ids.length) throw new RangeError('Medida inválida o duplicada');
    const cost=measures.reduce((sum,m)=>sum+m.cost,0);
    const unavailable=measures.some(m=>m.kind==='almacen' && capacity===0);
    const resources=measures.map(m=>m.resource).filter(Boolean);
    let reason='';
    if (unavailable) reason='La bodega no tiene capacidad confirmada.';
    else if (new Set(resources).size!==resources.length) reason='Dos convenios reclaman la misma reserva indivisible de bodega.';
    else if (cost>budget) reason='El costo supera el presupuesto disponible.';
    const sorted=[...ids].sort();
    if (reason) return {valid:false,reason,ids:sorted,cost,worst:null,counts:{},coverage:{}};
    const coverage={},counts={};
    for (const state of data.plan.states) {
      const people=new Set(state.detour?data.plan.enrolled:[]);
      for (const m of measures) {
        if (m.kind==='vial' && !state.detour) continue;
        const allotment=m.kind==='almacen'?m.people.slice(0,capacity):m.people;
        allotment.forEach(code=>people.add(code));
      }
      coverage[state.id]=[...people].sort();
      counts[state.id]=people.size;
    }
    return {valid:true,reason:'',ids:sorted,cost,coverage,counts,worst:Math.min(...Object.values(counts))};
  }
  function prevention({budget=data.plan.budget,capacity=data.plan.capacity,selected=[]}={}) {
    if (!Number.isSafeInteger(budget) || budget<0 || !Number.isInteger(capacity) || capacity<0 || capacity>data.plan.capacity)
      throw new RangeError('Revisa el presupuesto y las plazas disponibles');
    const base=planFor([],budget,capacity), manual=planFor(selected,budget,capacity);
    let optimal=base;
    const measures=data.plan.measures;
    for (let mask=1;mask<2**measures.length;mask++) {
      const ids=measures.filter((_,i)=>mask & (1<<i)).map(m=>m.id);
      const option=planFor(ids,budget,capacity);
      if (!option.valid) continue;
      if (option.worst>optimal.worst || (option.worst===optimal.worst &&
          (option.cost<optimal.cost || (option.cost===optimal.cost && option.ids.join('|')<optimal.ids.join('|'))))) {
        optimal=option;
      }
    }
    return {base,manual,optimal};
  }
  return {clock,eligibility,reactive,legacy,best,prevention};
});
