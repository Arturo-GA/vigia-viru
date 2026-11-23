(() => {
  'use strict';
  const host = document.getElementById('lector-partes');
  if (!host) return;
  host.innerHTML = `
    <details class="lector-box">
      <summary>Probar con otro parte de tránsito</summary>
      <div class="lector-body">
        <p>Escribe una actualización del tramo ficticio <b>T-01</b> o usa un ejemplo. El lector trabaja en este navegador y muestra el texto que respalda su lectura.</p>
        <label for="lector-ejemplo">Ejemplo de práctica</label>
        <select id="lector-ejemplo">
          <option value="open">Reapertura para camiones</option>
          <option value="closed">Cierre para carga</option>
          <option value="partial">Solo pasan vehículos livianos</option>
        </select>
        <label for="lector-texto">Parte observado ahora en el ejercicio</label>
        <textarea id="lector-texto" maxlength="420" rows="3" spellcheck="false"></textarea>
        <button id="lector-analizar" type="button">Interpretar el parte</button>
        <div id="lector-resultado" role="status" aria-live="polite" aria-atomic="true"></div>
        <label id="lector-cotejo" hidden><input type="checkbox" id="lector-confirmar"> Cotejé que esta frase corresponde al tramo y al momento del ejercicio. Acepto la lectura indicada para la carga.</label>
        <button type="button" id="lector-aplicar" disabled hidden>Aplicar al expediente</button>
        <details class="lector-metodo">
          <summary>Cómo interpreta el texto</summary>
          <p>El lector compara palabras y fragmentos con ${window.VigiaLector.exampleCount} frases mediante TF-IDF y similitud coseno. Para cambiar el estado exige una afirmación completa en el formato de práctica, alcance de carga en ambos sentidos y tu cotejo. Una restricción documentada puede dejar el estado en revisión. Usa un solo tramo y el reloj de la simulación. La comparación entre grupos usa reglas y relaciones explícitas.</p>
        </details>
      </div>
    </details>`;
  const field = host.querySelector('textarea');
  const sample = host.querySelector('select');
  const output = host.querySelector('#lector-resultado');
  const apply = host.querySelector('#lector-aplicar');
  const verify = host.querySelector('#lector-confirmar');
  const verifyLabel = host.querySelector('#lector-cotejo');
  const states = {open:'Paso habilitado', closed:'Tramo interrumpido', unverified:'Estado por confirmar'};
  let reading = null;
  let applied = false;
  function resetReading() {
    reading = null;
    applied = false;
    output.replaceChildren();
    apply.hidden = true;
    verifyLabel.hidden = true;
    verify.checked = false;
    apply.disabled = true;
  }
  function loadSample() {
    resetReading();
    field.value = window.VigiaLector.examples[sample.value];
  }
  loadSample();
  sample.addEventListener('change',loadSample);
  field.addEventListener('input',resetReading);
  host.querySelector('#lector-analizar').addEventListener('click', () => {
    reading = window.VigiaLector.read(field.value);
    const heading = document.createElement('strong');
    heading.textContent = reading.canApply ? states[reading.roadState] : 'Parte sin aplicar';
    const explanation = document.createElement('p');
    explanation.textContent = reading.reason;
    output.replaceChildren(heading,explanation);
    if (reading.quote) {
      const quote = document.createElement('blockquote');
      quote.textContent = reading.quote;
      output.append(quote);
    }
    applied = false;
    apply.hidden = !reading.canApply;
    verifyLabel.hidden = !reading.canApply;
    verify.checked = false;
    apply.disabled = true;
  });
  verify.addEventListener('change', () => { apply.disabled = !verify.checked; });
  apply.addEventListener('click', () => {
    if (!reading || !reading.canApply || !verify.checked || applied) return;
    applied = true;
    window.dispatchEvent(new CustomEvent('vigia:parte',{detail:{
      override:{roadState:reading.roadState,text:reading.quote},
      sourceText:reading.quote,tramo:reading.tramo,estado:states[reading.roadState]
    }}));
    const note = document.createElement('p');
    note.textContent = 'Actualización incorporada. La decisión y las fuentes están arriba en el expediente.';
    output.append(note);
    apply.hidden = true;
    verifyLabel.hidden = true;
  });
  window.addEventListener('vigia:escenario',event => {
    if (event.detail && event.detail.origin === 'manual') resetReading();
  });
})();
