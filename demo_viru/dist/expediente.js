(() => {
  "use strict";
  const engine = globalThis.VigiaDecision;
  const byId = id => document.getElementById(id);
  const escape = value => String(value ?? "").replace(/[&<>"']/g, char =>
    ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[char]);
  const storeKey = "vigia-expedientes-revelados-v1";
  let vistos;
  try {
    const saved = JSON.parse(sessionStorage.getItem(storeKey) || "[]");
    vistos = new Set(Array.isArray(saved) ? saved : []);
  } catch { vistos = new Set(); }
  const choices = new Map();
  let scenario = "base";
  let report = null;
  let result = null;
  let revealed = false;
  let started = performance.now();
  let fromReader = false;

  function remember() {
    vistos.add(scenario);
    try { sessionStorage.setItem(storeKey, JSON.stringify([...vistos])); }
    catch { /* The notebook preview may disable browser storage. */ }
  }

  function drawDocuments(docs) {
    byId("documentos").innerHTML = [...docs].sort((a,b) => a.time.localeCompare(b.time)).map(d =>
      '<details class="parte-exp" id="doc-' + escape(d.id) + '"><summary><time>' +
      escape(d.time) + '</time> ' + escape(d.title) + ' <small>· ' + escape(d.id) +
      '</small></summary><p>' + escape(d.text) + '</p></details>').join("");
    syncDocumentsButton();
  }

  function syncDocumentsButton() {
    const docs = [...byId("documentos").querySelectorAll("details")];
    const allOpen = docs.length > 0 && docs.every(d => d.open);
    byId("abrir-partes").setAttribute("aria-expanded", String(allOpen));
    byId("abrir-partes").textContent = allOpen ? "Contraer todos los documentos" : "Desplegar todos los documentos";
  }

  function sourceLinks(ids) {
    return ids.map(id => '<a href="#doc-' + escape(id) + '" data-documento="' + escape(id) +
      '">' + escape(id) + '</a>').join(" · ");
  }

  function renderCase() {
    result = engine.evaluate(scenario, report);
    byId("escenario").value = scenario;
    byId("reloj").textContent = result.nowLabel;
    byId("resumen-escenario").textContent = result.scenario.description;
    const note = byId("procedencia-escenario");
    note.hidden = !report;
    note.textContent = report ? "Parte de práctica L1 incorporado a las " + report.time + ". Lo puedes leer en los documentos del turno." : "";
    byId("probar-salida").textContent = scenario === "salio" ? "Volver a la alerta inicial" : "El camión ya salió";
    byId("camion-resultado").textContent = scenario === "salio" ? "Volver a la alerta inicial" : "¿Y si el camión ya salió?";
    drawDocuments(result.documents);
    byId("grupos").innerHTML = engine.groups.map(g => '<div class="grupo-exp"><span class="grupo-id">' +
      escape(g.id) + '</span><div><strong>' + escape(g.name) + '</strong><small>Agencia ' + escape(g.agency) +
      ' · ' + escape(g.product) + '</small></div><span class="grupo-cuenta">' + escape(g.count) +
      ' comercios</span></div>').join("");
    const options = engine.groups.map(g => [g.id, g.id + " · " + g.name]);
    options.push(["none","Reservar el cupo"]);
    byId("radios-grupos").innerHTML = options.map(([id,label]) =>
      '<label class="radio-exp"><input required type="radio" name="grupo" value="' + escape(id) +
      '"><span>' + escape(label) + '</span></label>').join("");
    byId("checks-grupos").innerHTML = engine.groups.map(g => [g.id, g.id, g.name]).concat([["none", "Ninguno", "Ningún grupo"]])
      .map(([id, label, name]) => '<label class="radio-exp"><input type="checkbox" name="vinculo" aria-label="' +
        escape(label + " · " + name) + '" value="' + escape(id) + '"><span>' + escape(label) + '</span></label>').join("");
    renderPanels();
  }

  function renderPanels() {
    const prior = choices.get(scenario);
    const reattempt = vistos.size > 0;
    byId("eleccion").hidden = revealed;
    byId("resultado").hidden = !revealed;
    byId("motivos").hidden = !revealed;
    byId("atajo-turno").href = revealed ? "#titulo-partes" : "#eleccion";
    byId("atajo-turno").textContent = revealed ? "Ver los documentos" : "Hacer mi elección";
    byId("ver-resumen").textContent = revealed ? "Ir al resultado" : "Ver decisión de Vigía";
    byId("modo-intento").hidden = !reattempt && !fromReader;
    byId("modo-intento").textContent = fromReader ? "Exploración con un parte ingresado por ti." :
      prior ? "Ya registraste una primera elección para esta situación. Una nueva elección será de práctica." :
      "Ya viste una decisión con estas fichas. Los escenarios comparten la misma cartera. La siguiente elección será de práctica.";
    if (!revealed) {
      // Keep the answer out of the DOM until the documents have been examined or skipped.
      ["prioridad", "accion", "holgura", "comparacion", "comparacion-vinculos", "observacion", "motivos-filas"]
        .forEach(id => byId(id).replaceChildren());
    }
  }

  function reveal(attempt = null, focus = true) {
    revealed = true;
    remember();
    renderPanels();
    const p = result.priority;
    byId("consulta-voluntaria").hidden = !p;
    byId("consulta-voluntaria").open = false;
    byId("prioridad").textContent = p ? p.id + " · " + p.name : "Reservar el cupo";
    byId("accion").textContent = p ?
      "La agencia " + p.agency + " puede verificar con el proveedor si conviene modificar el próximo pedido de " +
      p.count + " comercios. Cada comerciante confirma si participa." :
      "En este turno, ninguna ficha justifica abrir una verificación de pedido. Revisa los motivos por grupo.";
    byId("holgura").textContent = p ? result.nowLabel + " + " + result.checkMinutes + " min de gestión. Quedan " +
      p.slack + " min de holgura hasta las " + p.deadlineLabel + "." :
      result.exposedCount + " comercios con exposición confirmada a la interrupción en los datos vigentes.";
    const feedback = byId("comparacion");
    if (attempt) {
      const compared = engine.compare(scenario, attempt.choice, report);
      feedback.innerHTML = "<h3>" + escape(compared.headline) + "</h3><p>" + escape(compared.detail) +
        "</p><p class='bajada-exp'>" + escape(attempt.practice ? "Elección de práctica" : "Primera elección sin revelar la cartera") +
        " · " + escape(attempt.choice === "none" ? "Reservar el cupo" : attempt.choice) + " · " + escape(attempt.seconds) + " s transcurridos.</p>";
    } else {
      feedback.innerHTML = "<h3>Referencia para un analista</h3><p>Con todos los documentos y el criterio de prioridad, la respuesta de referencia es <strong>" +
        escape(p ? p.id + " · " + p.market : "reservar el cupo") +
        "</strong>. Una coincidencia es esperable. Esta consulta muestra la referencia sin comparar una nueva elección.</p>";
    }
    const comparison = byId("comparacion-vinculos");
    comparison.replaceChildren();
    if (attempt) {
      if (attempt.links === null) {
        comparison.innerHTML = "<h3>Cruce de dependencias</h3><p>Omitiste la pregunta opcional. La decisión de prioridad por sí sola no permite saber si identificaste todos los vínculos.</p>";
      } else {
        const diagnostic = engine.compareDependencies(attempt.links);
        const findings = [];
        if (diagnostic.missed.length) findings.push("Faltaron en tu selección los grupos " + diagnostic.missed.join(", ") + ".");
        if (diagnostic.extra.length) findings.push("Señalaste sin vínculo vigente a " + diagnostic.extra.join(", ") + ".");
        if (!findings.length) findings.push("Identificaste todos los vínculos vigentes del expediente.");
        comparison.innerHTML = "<h3>Grupos vinculados a T-01</h3><p>" + escape(findings.join(" ")) +
          "</p><p class='bajada-exp'>Elegiste " + escape(diagnostic.selected.join(", ") || "ninguno") +
          ". Las fichas vinculan " + escape(diagnostic.expected.join(", ")) + ". " +
          escape(attempt.priorNetwork ? "Lectura de práctica con una cartera ya revelada." : "Primera lectura registrada en esta sesión.") + "</p>";
        for (const id of diagnostic.missed) {
          const group = result.ranked.find(g => g.id === id);
          comparison.insertAdjacentHTML("beforeend", "<p class='bajada-exp'>" + escape(group.chain.join(" → ")) +
            ". Ver " + sourceLinks(group.evidence) + ".</p>");
        }
      }
    }
    const observed = byId("observacion");
    if (p) {
      const chain = p.chain.join(" → ");
      observed.innerHTML = "<h3>Dependencia del pedido</h3><p>" + escape(chain) +
        ".</p><p class='bajada-exp'>Documentos " + sourceLinks(p.evidence) + ".</p>";
    } else {
      const affected = result.ranked.find(r => r.chain.includes("T-01") && r.exposure !== "historical");
      observed.innerHTML = affected ? "<h3>Qué impide actuar</h3><p>" + escape(affected.reason) +
        "</p><p class='bajada-exp'>Documentos " + sourceLinks(affected.evidence) + ".</p>" : "";
    }
    byId("motivos-filas").innerHTML = result.ranked.map(g =>
      '<details class="fila-motivo"><summary>' + escape(g.id + " · " + g.name + " — " + g.statusLabel) +
      '</summary><p><strong>' + escape(g.action) + '.</strong> ' + escape(g.reason) +
      '</p><p>' + escape(g.exposureLabel + " · " + g.chain.join(" → ")) +
      '.</p><p>Documentos ' + sourceLinks(g.evidence) + '.</p></details>').join("");
    if (focus) focusResult();
    byId("estado-accesible").textContent = "Decisión actualizada. " + byId("prioridad").textContent + ".";
  }

  function focusResult() {
    byId("resultado-titulo").focus({preventScroll:true});
    byId("resultado").scrollIntoView({block:"start", behavior:"instant"});
  }

  function selectScenario(id, inputReport = null, origin = "manual", show = revealed) {
    scenario = id;
    report = inputReport;
    fromReader = origin === "lector";
    started = performance.now();
    revealed = false;
    renderCase();
    if (show) reveal(null, false);
    window.dispatchEvent(new CustomEvent("vigia:escenario", {detail: {scenarioId: scenario, origin}}));
    byId("estado-accesible").textContent = "Escenario actualizado. " + result.scenario.label +
      (show ? ". " + byId("prioridad").textContent : ". Puedes elegir un grupo antes de revelar el resultado.");
  }

  byId("escenario").innerHTML = engine.scenarios.map(s => '<option value="' + escape(s.id) + '">' + escape(s.label) + '</option>').join("");
  byId("referencias").innerHTML = engine.sources.map(s => '<p class="referencia-exp"><a href="' +
    escape(s.url) + '" target="_blank" rel="noopener noreferrer">' + escape(s.title) +
    '</a> <span>' + escape(s.detail) + '</span></p>').join("");
  byId("escenario").addEventListener("change", event => selectScenario(event.target.value));
  byId("abrir-partes").addEventListener("click", () => {
    const open = byId("abrir-partes").getAttribute("aria-expanded") !== "true";
    byId("documentos").querySelectorAll("details").forEach(doc => { doc.open = open; });
    syncDocumentsButton();
  });
  byId("documentos").addEventListener("toggle", syncDocumentsButton, true);
  function toggleTruck() {
    selectScenario(scenario === "salio" ? "base" : "salio", null, "manual", revealed);
    if (revealed) focusResult();
  }
  byId("probar-salida").addEventListener("click", toggleTruck);
  byId("camion-resultado").addEventListener("click", toggleTruck);
  byId("form-eleccion").addEventListener("submit", event => {
    event.preventDefault();
    const input = document.querySelector("input[name=grupo]:checked");
    if (!input) return;
    const checked = Array.from(document.querySelectorAll("input[name=vinculo]:checked"), item => item.value);
    const links = checked.length ? checked.filter(id => id !== "none") : null;
    const attempt = {choice: input.value, links, priorNetwork: vistos.size > 0 || fromReader, practice: vistos.size > 0 || fromReader,
      seconds: Math.round((performance.now() - started) / 1000)};
    if (!attempt.practice) choices.set(scenario, attempt);
    reveal(attempt);
  });
  byId("checks-grupos").addEventListener("change", event => {
    const input = event.target;
    if (!input.checked) return;
    byId("checks-grupos").querySelectorAll("input").forEach(other => {
      if (input !== other && (input.value === "none" || other.value === "none")) other.checked = false;
    });
  });
  byId("ver-decision").addEventListener("click", () => reveal());
  byId("ver-resumen").addEventListener("click", () => {
    if (revealed) focusResult();
    else reveal();
  });
  byId("volver-expediente").addEventListener("click", () => {
    revealed = false;
    started = performance.now();
    byId("form-eleccion").reset();
    renderPanels();
    byId("radios-grupos").querySelector("input").focus();
  });
  document.addEventListener("click", event => {
    const link = event.target.closest("a[data-documento]");
    if (!link) return;
    const doc = byId("doc-" + link.dataset.documento);
    if (!doc) return;
    event.preventDefault();
    doc.open = true;
    doc.querySelector("summary").focus();
    doc.scrollIntoView({block: "center"});
  });
  window.addEventListener("vigia:parte", event => {
    const info = event.detail;
    if (!info?.override) return;
    const input = {...info.override, time: engine.evaluate(scenario).nowLabel};
    selectScenario(scenario, input, "lector", true);
    focusResult();
  });
  renderCase();
})();
