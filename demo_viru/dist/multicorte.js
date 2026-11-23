(() => {
  'use strict';
  const data = globalThis.VigiaMultiData;
  const motor = globalThis.VigiaMultiMotor;
  const $ = id => document.getElementById(id);
  const esc = value => String(value ?? '').replace(/[&<>"']/g, ch =>
    ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  const link = source => '<a target="_blank" rel="noopener noreferrer" href="' +
    esc(source.url) + '">' + esc(source.title) + '</a>';
  const money = n => new Intl.NumberFormat('es-PE',{style:'currency',currency:'PEN',
    minimumFractionDigits:0, maximumFractionDigits:0}).format(n);
  const option = (value, label) => '<option value="' + esc(value) + '">' + esc(label) + '</option>';
  const steps = ['Primera','Segunda','Tercera'];
  const plan = data.plan;
  let episode = data.episodes[0];
  const seenEpisodes = new Set();

  function changeView(hash = location.hash) {
    const trial = hash === '#prueba';
    $('prevencion').hidden = trial;
    $('prueba').hidden = !trial;
    for (const id of ['prevencion','prueba']) {
      const current = $(id).hidden === false;
      if (current) $('nav-'+id).setAttribute('aria-current','page');
      else $('nav-'+id).removeAttribute('aria-current');
    }
  }
  window.addEventListener('hashchange',() => {
    changeView();
    window.scrollTo({top:0});
    $('contenido').focus({preventScroll:true});
  });
  // A relative fragment in a notebook's srcdoc can resolve to the document hosting it.
  if (location.protocol === 'about:') {
    for (const anchor of document.querySelectorAll('a[href="#prevencion"], a[href="#prueba"]')) {
      anchor.addEventListener('click',event => {
        event.preventDefault();
        changeView(anchor.getAttribute('href'));
        window.scrollTo({top:0});
        $('contenido').focus({preventScroll:true});
      });
    }
  }
  changeView();

  function planNames(ids) {
    return ids.length ? ids.map(id => plan.measures.find(m => m.id === id).name).join(' + ') :
      'Conservar el presupuesto';
  }
  function initPlan() {
    $('presupuesto').value = plan.budget;
    $('presupuesto').max = 3000;
    $('capacidad').innerHTML = Array.from({length:plan.capacity+1}, (_,i) =>
      option(i,i === 0 ? '0 · Almacén sin confirmar' : i + ' negocios')).join('');
    $('capacidad').value = plan.capacity;
    $('plan-escenario').innerHTML = plan.states.map(s => option(s.id,s.label)).join('');
    $('plan-escenario').value = 'abril17';
    $('plan-fuentes').innerHTML = 'Estados viales usados en la prueba: '+data.episodes.map(e => link(e.source)).join(' · ')+'.';
    $('medidas').insertAdjacentHTML('beforeend',plan.measures.map(m =>
      '<label class="medida"><input type="checkbox" name="medida" value="'+esc(m.id)+'">' +
      '<span><strong>'+esc(m.name)+'</strong><small>'+esc(m.description)+'</small>' +
      '<span class="costo">'+esc(money(m.cost))+'</span></span></label>').join(''));
    for (const control of ['capacidad','plan-escenario','medidas']) $(control).addEventListener('change',drawPlan);
    $('presupuesto').addEventListener('input',drawPlan);
    drawPlan();
  }
  function drawPlan() {
    const budget = $('presupuesto').valueAsNumber;
    const valid = Number.isInteger(budget) && budget >= 0 && budget <= 3000;
    $('presupuesto').setAttribute('aria-invalid',String(!valid));
    $('pres-error').textContent = valid ? '' : 'Ingresa una cantidad entera entre S/ 0 y S/ 3.000.';
    if (!valid) {
      $('plan-salida').textContent = 'Ajusta el presupuesto para evaluar el plan.';
      $('plan-manual').replaceChildren();
      return;
    }
    const selected = [...$('medidas').querySelectorAll('input:checked')].map(input => input.value);
    const state = plan.states.find(s => s.id === $('plan-escenario').value);
    const outcome = motor.prevention({budget,capacity:Number($('capacidad').value),selected});
    const best = outcome.optimal;
    const tested = outcome.manual;
    const truck = motor.prevention({budget,capacity:Number($('capacidad').value),selected:['camion']}).manual;
    $('plan-salida').innerHTML = '<p><b>'+esc(planNames(best.ids))+'</b> · '+esc(money(best.cost))+'</p>'+
      '<p><span class="cifra">'+esc(best.counts[state.id])+' de '+esc(plan.total)+'</span>negocios simulados con respaldo para una entrega por comercio.</p>'+
      '<p class="fine">'+esc(state.note)+'</p><p class="corte-result">En el peor de los tres escenarios, '+
      '<b>'+esc(best.worst)+' de '+esc(plan.total)+'</b> conservan una opción. El criterio elige el mayor mínimo y, en empate, el menor costo.</p>'+
      (truck.valid ? '<details class="plan-comparado"><summary>Comparar con contratar solo otro transportista</summary>'+
        '<table class="comparacion"><thead><tr><th scope="col">Cierres</th><th scope="col">Solo camión</th><th scope="col">Plan</th></tr></thead><tbody>'+
        plan.states.map(s => '<tr><th scope="row">'+esc(s.label)+'</th><td>'+esc(truck.counts[s.id])+
          '</td><td>'+esc(best.counts[s.id])+'</td></tr>').join('')+'</tbody></table></details>' : '');
    const manual = $('plan-manual');
    manual.className = 'corte-result';
    manual.innerHTML = '<h3>'+ (selected.length ? 'Tu combinación' : 'Sin contratar medidas') +'</h3>' +
      (tested.valid ? '<p>'+esc(tested.counts[state.id])+' de '+esc(plan.total)+' con respaldo en el escenario seleccionado · '+
        esc(money(tested.cost))+' de costo simulado.</p>' +
        '<p class="fine">Peor escenario con esta combinación: '+esc(tested.worst)+' negocios.</p>'
      : '<p class="error">'+esc(tested.reason)+'</p>');
  }

  function trial() {
    episode = data.episodes.find(e => e.id === $('episodio').value);
    $('hora-boletin').textContent = 'Edición '+episode.issue+'. '+episode.snapshot;
    $('vias').innerHTML = episode.roads.map(r => '<p><b>'+esc(r.id)+' · '+esc(r.code)+'</b> '+
      esc(r.place)+'<br><small>'+esc(r.note)+'</small></p>').join('');
    $('fuente-boletin').innerHTML = link(episode.source)+' · La hora de recepción del ejercicio coincide por supuesto con la edición del parte.';
    $('grupos').innerHTML = episode.groups.map(g => '<details class="grupo"><summary><strong>'+
      esc(g.id)+' · '+esc(g.market)+'</strong><span>'+esc(g.count)+' negocios · vence '+esc(motor.clock(g.deadline))+'</span></summary>'+
      '<p><b>Pedido principal.</b> '+esc(g.lane)+'</p><p><b>Respaldo.</b> '+esc(g.backup)+'</p>'+
      '<p>'+esc(g.note)+'</p></details>').join('') +
      '<p class="fine">Referencias de ubicación de mercados: '+data.marketSources.map(link).join(' · ')+'.</p>';
    const choices = option('','Dejar sin asignar') + episode.groups.map(g=>option(g.id,g.id+' · '+g.market)).join('');
    $('turnos').innerHTML = steps.map((s,i) =>
      '<div class="turno-row"><label for="slot-'+i+'">'+s+' · termina '+esc(motor.clock(episode.start + (i+1)*12))+
      '</label><select id="slot-'+i+'">'+choices+'</select></div>').join('');
    $('orden').hidden = false;
    $('turno-salida').hidden = true;
    $('turno-salida').replaceChildren();
    $('orden-error').textContent = '';
  }
  function describeVisit(visit) {
    return '<li><b>'+esc(visit.id)+'</b> · '+esc(motor.clock(visit.finish))+' · '+
      (visit.valid ? esc(visit.count)+' negocios verificables' : 'sin cobertura: '+esc(visit.reason))+'.</li>';
  }
  function showComparison(sequence) {
    const optimal = motor.best(episode);
    const legacy = motor.legacy(episode);
    const result = sequence === null ? null : motor.reactive(episode, sequence);
    const results = [];
    if (result) results.push(['Tu elección',result]);
    results.push(['Vigía anterior · menor plazo',legacy],['Máximo verificable',optimal]);
    for (const entry of episode.blind) results.push([entry.name, motor.reactive(episode,entry.sequence)]);
    const comparators = episode.blind.map(a => motor.reactive(episode,a.sequence));
    const same = comparators.every(a => a.sequence.join('|') === optimal.sequence.join('|'));
    const freshness = episode.id === '2023' ? '<p class="fine">Si se simulan 12 minutos adicionales para reconfirmar el estado de las vías antes de atender, el máximo baja de '+esc(optimal.count)+' a '+esc(motor.best(episode,12).count)+' negocios con verificación a tiempo.</p>' : '';
    const delta = optimal.count - legacy.count;
    const added = optimal.sequence.filter(id => !legacy.sequence.includes(id));
    const removed = legacy.sequence.filter(id => !optimal.sequence.includes(id));
    const marketGroup = id => id+' · '+episode.groups.find(g=>g.id===id).market;
    const difference = added.length && removed.length ? '<p class="fine">Al optimizar la secuencia entra '+
      esc(added.map(marketGroup).join(', '))+' y sale '+esc(removed.map(marketGroup).join(', '))+
      '. El cambio frente al criterio de menor plazo es de '+esc(delta)+' negocios simulados.</p>' : '';
    const newAttempt = !seenEpisodes.has(episode.id);
    seenEpisodes.add(episode.id);
    const output = $('turno-salida');
    output.innerHTML = '<h3>Resultado del turno simulado</h3><table class="comparacion"><thead><tr><th scope="col">Método</th>'+
      '<th scope="col">Orden</th><th scope="col">Negocios</th></tr></thead><tbody>'+
      results.map(([name,r])=>'<tr><th scope="row">'+esc(name)+'</th><td>'+esc(r.sequence.join(' → ')||'Ninguno')+
        '</td><td>'+esc(r.count)+'</td></tr>').join('')+'</tbody></table>'+
      difference+(result ? '<p class="fine">'+(newAttempt ? 'Primer intento de este episodio en esta sesión.' :
        'Intento de práctica tras revelar el episodio.')+'</p><ul>'+result.visits.map(describeVisit).join('')+'</ul>' : '')+
      '<p>'+ (same ? 'Los dos comparadores a ciegas identificaron los mismos grupos en el mismo orden que el óptimo.' :
        'La tabla contrasta las secuencias de los comparadores a ciegas con el óptimo.') +
      ' Fueron dos evaluaciones con IA sobre las mismas fichas simuladas. Las fuentes públicas documentan los cierres; los pedidos del ensayo no prueban entregas reales.</p>'+
      freshness+'<button type="button" class="secundario" id="intentar">Volver a elegir</button>';
    $('orden').hidden = true;
    output.hidden = false;
    output.focus({preventScroll:true});
    output.scrollIntoView({block:'nearest'});
    $('intentar').addEventListener('click',() => { trial(); $('slot-0').focus(); });
  }

  $('episodio').innerHTML = data.episodes.map(e => option(e.id,e.title)).join('');
  $('episodio').addEventListener('change',trial);
  $('orden').addEventListener('submit',event => {
    event.preventDefault();
    const chosen = steps.map((_, i) => $('slot-'+i).value);
    const picks = chosen.filter(Boolean);
    const invalid = chosen.some((id,i)=>id && chosen.slice(0,i).includes('')) || new Set(picks).size !== picks.length;
    if (invalid) {
      $('orden-error').textContent = 'Usa grupos distintos y completa los turnos en orden desde el primero.';
      return;
    }
    showComparison(picks);
  });
  $('revelar').addEventListener('click',() => showComparison(null));
  initPlan();
  trial();
})();
