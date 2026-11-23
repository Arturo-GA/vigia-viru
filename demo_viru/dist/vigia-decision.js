/* Motor de la prueba de escritorio. Todos los documentos operativos son ficticios. */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.VigiaDecision = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const caseDate = "18 de noviembre de 2026";
  const road = "T-01";
  const checkMinutes = 15;
  const formatTime = minutes =>
    [Math.floor(minutes / 60), minutes % 60].map(value => String(value).padStart(2, "0")).join(":");

  // «count» cuenta negocios distintos asignados a un único grupo en esta cartera simulada.
  // La hora límite corresponde a la opción conjunta de consultar un despacho, no a las ventas.
  const groups = [
    {id: "G1", name: "Mayoristas de Moshoqueque", market: "Moshoqueque", agency: "José Leonardo Ortiz", product: "Papa", count: 8, deadline: 635, via: "Central Norte"},
    {id: "G2", name: "Minoristas del Modelo", market: "Modelo de Chiclayo", agency: "Chiclayo Centro", product: "Papa", count: 6, deadline: 655, via: "Depósito Unión"},
    {id: "G3", name: "Minoristas de Lambayeque", market: "Modelo de Lambayeque", agency: "Lambayeque", product: "Papa", count: 14, deadline: 640, via: "Origen actual pendiente"},
    {id: "G4", name: "Puestos de José Balta", market: "José Balta", agency: "Chiclayo Centro", product: "Papa", count: 5, deadline: 642, via: "Almacén Costa"},
  ].map(g => ({...g, label: g.name, deadlineLabel: formatTime(g.deadline)}));

  const sources = [
    {title: "UNPRG · Estudio de comercialización de papa en 2019", url: "https://repositorio.unprg.edu.pe/handle/20.500.12893/10951", detail: "Quince de 30 mayoristas encuestados declararon Cutervo como procedencia. El estudio documenta ventas a los mercados Modelo de Chiclayo y Lambayeque. No identifica a prestatarios ni confirma rutas del ejercicio."},
    {title: "La Industria · Regreso de camiones, marzo de 2023", url: "https://laindustriadechiclayo.pe/noticia/1679085118-moshoqueque-vuelve-a-recibir-camiones-", detail: "Los comerciantes reportaron la llegada parcial de mercadería y dificultades de acceso de compradores. Reabrir una vía no garantiza normalidad comercial."}
  ];

  const scenarios = [
    {id: "base", label: "Alerta inicial", description: "Hay una verificación disponible. Decide a qué grupo dedicarla.", time: 600},
    {id: "salio", label: "El camión ya salió", description: "El proveedor de Moshoqueque comunica que despachó el pedido completo.", time: 600},
    {id: "stock", label: "Inventario insuficiente", description: "Moshoqueque corrige sus existencias para la venta.", time: 600},
    {id: "misma-via", label: "La reposición usa la misma vía", description: "El proveedor corrige la procedencia de la segunda entrega de Moshoqueque.", time: 600},
    {id: "avisado", label: "El proveedor se adelantó", description: "Moshoqueque ya recibió el aviso y gestionó este pedido.", time: 600},
    {id: "tarde", label: "Llegamos tarde", description: "La mesa recibe el expediente después de los dos plazos operativos.", time: 680},
    {id: "reapertura", label: "Reapertura confirmada", description: "Una actualización del mismo emisor cancela la interrupción en T-01.", time: 600},
    {id: "conflicto", label: "Reportes contradictorios", description: "Un segundo reporte discrepa sobre la transitabilidad y falta validación.", time: 600}
  ];

  // El ensayo usa exactamente los mismos hechos para el cuaderno del analista y el motor.
  // La referencia comercial histórica se conserva como pista, sin promoverla a vínculo vigente.
  const links = [
    {from: "G1", to: "Central Norte", state: "actual", doc: "F1"},
    {from: "G2", to: "Depósito Unión", state: "actual", doc: "F2"},
    {from: "Depósito Unión", to: "Central Norte", state: "actual", doc: "D2"},
    {from: "Central Norte", to: road, state: "actual", doc: "D1"},
    {from: "G3", to: "Central Norte", state: "histórico", doc: "F3"},
    {from: "G4", to: "Almacén Costa", state: "actual", doc: "F4"},
    {from: "Almacén Costa", to: "C-02", state: "actual", doc: "D1"},
  ];

  // Una ficha de proveedor por pedido agrupado. La aceptación individual se verifica al contactar.
  // La segunda entrega viable procede de una reserva distinta al lote principal, no de una garantía de reapertura.
  const initialOrder = {dispatched: false, enoughStock: true, independentDelivery: true, managed: false};
  const updates = {
    salio: {group: "G1", patch: {dispatched: true}, text: "Moshoqueque. El camión salió con todo el pedido a las 09:52. El proveedor ya no acepta modificaciones para este lote."},
    stock: {group: "G1", patch: {enoughStock: false}, text: "Moshoqueque. Corrección al inventario: las existencias solo alcanzan hasta hoy a las 13:00. La reposición comprometida es mañana a las 08:00."},
    "misma-via": {group: "G1", patch: {independentDelivery: false}, text: "Moshoqueque. El proveedor retira la confirmación de la reserva local. Ambas entregas dependen ahora de T-01 y carecen de segunda fecha viable."},
    avisado: {group: "G1", patch: {managed: true}, text: "Moshoqueque. La asociación recibió el aviso del proveedor a las 09:41. A las 09:54 las partes confirmaron que ya gestionaron la opción de modificar este lote."},
    reapertura: {roadState: "open", text: "El emisor del parte P1 confirma la reapertura total de T-01 desde las 09:55. Este parte sustituye a P1 para el mismo tramo y ambos sentidos."},
    conflicto: {roadState: "unverified", text: "Un segundo informante indica que habría paso en T-01. No precisa sentido ni segmento. El emisor de P1 aún no confirma el alcance del cambio."}
  };

  function document(id, title, time, text, kind) {
    return {id, title, time, text, kind, sourceType: "simulado"};
  }
  function orderText(g) {
    if (g.id === "G3") return "La asociación recuerda que se abastecía con Central Norte en una campaña anterior. Aún se desconoce el origen de la compra de hoy. Una ficha antigua anotó 10:40 como hora de consulta; falta validar si sigue vigente.";
    const origin = g.id === "G4" ? "Existe stock físico en Almacén Costa para todo el pedido." :
      "Si el grupo participa, el proveedor tiene una reserva física distinta en Chiclayo para la segunda entrega mañana a las 08:00. Se reportan existencias para vender hasta esa hora.";
    return `El pedido principal figura con ${g.via}. Según el proveedor, todavía no ha salido y admite una consulta de cambio hasta las ${g.deadlineLabel}. ${origin} La agencia debe confirmar adhesión y costo con las partes; la demo no asigna un ahorro.`;
  }

  function documentsFor(scenario) {
    const docs = [
      document("P1", "Parte de tránsito", "09:20", "T-01 está interrumpido en ambos sentidos. El parte identifica el tramo T-01; no se ha publicado una hora garantizada de reapertura.", "Vía"),
      document("D1", "Programación de transporte", "09:28", "La distribuidora Central Norte utiliza T-01 para sus envíos principales de hoy. Cada pedido agrupado sale en un vehículo diferente y se puede modificar por separado hasta su despacho y hora límite. El Almacén Costa ya tiene existencias en Chiclayo y reparte por C-02 sin atravesar T-01.", "Transporte"),
      document("D2", "Nota de recepción del Depósito Unión", "09:32", "La reposición principal que debe recibir hoy el Depósito Unión procede de Central Norte. Ese despacho todavía no ingresó al depósito. Su reserva para una segunda entrega está separada del pedido principal.", "Recepción"),
    ];
    for (const g of groups) docs.push(document("F" + g.id.slice(1), "Ficha de " + g.market, "09:37",
      `${g.count} negocios simulados de ${g.product.toLowerCase()}. ${orderText(g)}`, "Grupo"));
    const update = updates[scenario.id];
    if (update) docs.push(document("U1", "Actualización del expediente", "09:58", update.text, update.group ? "Pedido" : "Vía"));
    return docs;
  }

  function trace(id) {
    const chain = [id];
    const evidence = [];
    let next = id;
    let historical = false;
    while (true) {
      const link = links.find(edge => edge.from === next);
      if (!link) break;
      if (chain.includes(link.to)) throw new Error("Ciclo en la cadena de abastecimiento");
      historical = historical || link.state === "histórico";
      evidence.push(link.doc);
      chain.push(link.to);
      next = link.to;
    }
    return {chain, documents: evidence, historical, affected: next === road};
  }

  function evaluateRow(group, scenario, update, external) {
    const path = trace(group.id);
    const roadState = external?.effective ? external.roadState : (update?.roadState || "closed");
    const groupUpdate = update?.group === group.id;
    const order = {...initialOrder, ...(groupUpdate ? update.patch : {})};
    const evidence = ["P1", ...path.documents];
    if (groupUpdate || update?.roadState) evidence.push("U1");
    if (external?.effective && path.affected) evidence.push("L1");
    const deadline = group.deadline;
    const slack = deadline - scenario.time - checkMinutes;
    let exposure = "confirmed", exposureLabel = "Vínculo vigente con el tramo";
    let status = "eligible", statusLabel = "Verificación posible", action = "Verificar el pedido";
    let reason = "Hay un pedido consultable, existencias hasta la reposición y una segunda entrega disponible. Confirmar recargo y participación con el proveedor y los comerciantes.";
    if (path.historical) {
      exposure = "historical"; exposureLabel = "Antecedente histórico"; status = "unknown"; statusLabel = "Origen pendiente"; action = "Actualizar el origen";
      reason = "La asociación solo registra una procedencia de una campaña pasada. Falta el vínculo del pedido actual para asignarlo a T-01.";
    } else if (!path.affected) {
      exposure = "other"; exposureLabel = "Abastecimiento independiente"; status = "unaffected"; statusLabel = "Fuera del tramo"; action = "Conservar el seguimiento habitual";
      reason = "El pedido principal está en un almacén de Chiclayo y se distribuye por C-02. El reporte se refiere a T-01.";
    } else if (roadState === "open") {
      exposure = "inactive"; exposureLabel = "Tramo reabierto"; status = "withdrawn"; statusLabel = "Retirar esta alerta"; action = "Cerrar la alerta por T-01";
      reason = "El parte vigente confirma la reapertura para la carga en el tramo del ejercicio. Otros riesgos, como acceso local o demanda, requieren su propia evidencia.";
    } else if (roadState === "unverified") {
      exposure = "uncertain"; exposureLabel = "Estado del tramo en duda"; status = "unknown"; statusLabel = "Cotejar los partes"; action = "Pedir confirmación al emisor";
      reason = "Los documentos discrepan y falta precisión sobre el segmento o sentido transitable. Mantener pendiente la actuación sobre el pedido.";
    } else if (order.dispatched) {
      status = "dispatched"; statusLabel = "Camión despachado"; action = "Cerrar la opción de modificar";
      reason = "El camión ya salió con el lote completo. El grupo conserva la dependencia de T-01, pero este proveedor ya no puede modificar el pedido.";
    } else if (order.managed) {
      status = "managed"; statusLabel = "Ya gestionado"; action = "Evitar duplicar la gestión";
      reason = "El proveedor y la asociación gestionaron el pedido antes de la revisión de la Caja. Se conserva la exposición y se libera el cupo.";
    } else if (slack <= 0) {
      status = "late"; statusLabel = "Sin tiempo útil"; action = "Cerrar esta oportunidad";
      reason = `Para consultar el pedido se requieren ${checkMinutes} min y un margen positivo antes de las ${group.deadlineLabel}. La ventana de actuación se agotó.`;
    } else if (!order.enoughStock) {
      status = "stock"; statusLabel = "Existencias insuficientes"; action = "Mantener el pedido";
      reason = "La corrección muestra que las existencias se agotan antes de la reposición. Fraccionar el pedido podría dejar al grupo sin producto para vender.";
    } else if (!order.independentDelivery) {
      status = "same_road"; statusLabel = "Reposición sin confirmar"; action = "Descartar el fraccionamiento";
      reason = "La segunda entrega depende del mismo tramo y carece de una fecha viable. Dividir la carga no resuelve esa dependencia.";
    }
    return {...group, status, statusLabel, action, reason, exposure, exposureLabel, slack, deadline,
      evidence: [...new Set(evidence)], chain: path.chain, checkMinutes, order};
  }

  function externalReport(report, scenario) {
    if (!report) return null;
    if (!["open", "closed", "unverified"].includes(report.roadState)) throw new RangeError("Estado de tramo inválido");
    if (typeof report.text !== "string" || !report.text.trim()) throw new RangeError("Se necesita el texto del parte");
    const time = report.time || formatTime(scenario.time);
    if (!/^([01]\d|2[0-3]):[0-5]\d$/.test(time)) throw new RangeError("La hora del parte debe expresarse como HH:MM");
    const [hour, minute] = time.split(":").map(Number);
    const at = hour * 60 + minute;
    const latestRoadReport = updates[scenario.id]?.roadState ? 598 : 560;
    // El reporte inicial P1 se recibió a las 09:20. Una actualización vial U1 se recibió a las 09:58.
    if (at > scenario.time) throw new RangeError("El parte es posterior al reloj del ejercicio");
    const previousState = updates[scenario.id]?.roadState || "closed";
    const simultaneousConflict = at === latestRoadReport && previousState !== report.roadState;
    return {roadState: simultaneousConflict ? "unverified" : report.roadState, text: report.text.trim(),
      time, effective: at >= latestRoadReport};
  }

  function evaluate(scenarioId = "base", report = null) {
    const scenario = scenarios.find(s => s.id === scenarioId);
    if (!scenario) throw new RangeError("Escenario desconocido: " + scenarioId);
    const update = updates[scenario.id];
    const documents = documentsFor(scenario);
    const external = externalReport(report, scenario);
    if (external) {
      documents.push(document("L1", "Parte aportado al ejercicio", external.time, external.text, "Vía"));
    }
    const ranked = groups.map(g => evaluateRow(g, scenario, update, external));
    ranked.sort((a, b) => {
      const aEligible = a.status === "eligible", bEligible = b.status === "eligible";
      if (aEligible !== bEligible) return Number(bEligible) - Number(aEligible);
      if (aEligible) return a.slack - b.slack || b.count - a.count || a.id.localeCompare(b.id);
      return a.id.localeCompare(b.id);
    });
    const priority = ranked.find(g => g.status === "eligible") || null;
    const exposedCount = ranked.filter(g => g.exposure === "confirmed").reduce((sum,g) => sum + g.count,0);
    return {scenario, now: scenario.time, nowLabel: formatTime(scenario.time), caseDate, ranked, priority,
      exposedCount, documents, evidence: documents, checkMinutes, capacity: 1, report: external,
      criterion: "Dedicar el único cupo al pedido verificable con menor margen positivo después de 15 minutos de gestión. En empate, mayor número de negocios."};
  }

  function compare(scenarioId, choiceId, report = null) {
    const result = evaluate(scenarioId, report);
    const expected = result.priority?.id || "none";
    if (choiceId !== "none" && !groups.some(g => g.id === choiceId)) throw new RangeError("Selecciona un grupo o reserva el cupo.");
    const choice = result.ranked.find(g => g.id === choiceId) || null;
    const correct = choiceId === expected;
    let headline = "Hay una diferencia de criterio";
    let detail;
    if (correct) {
      headline = "Coinciden las decisiones";
      detail = result.priority ? "Con los mismos documentos, tu lectura identifica el mismo grupo que las reglas de Vigía. En esta decisión no se observa una oportunidad adicional." :
        "Ambas lecturas reservan el cupo de verificación de pedidos. No hay una intervención viable acreditada con estas fichas.";
    } else if (result.priority) {
      detail = choice ? `Tu grupo: ${choice.status === "eligible" ? "también es verificable, pero tiene más margen antes del plazo." : choice.reason} ` : "Has reservado el cupo. ";
      detail += `${result.priority.name} aún dispone de ${result.priority.slack} min de margen después de verificar. Este contraste mide una elección de escritorio, no una entrega protegida.`;
    } else {
      detail = `${choice.reason} Las reglas reservan el cupo mientras no haya una opción verificable antes del vencimiento.`;
    }
    return {correct, expected, choice: choiceId, analystGroup: choice, expectedGroup: result.priority,
      headline, detail};
  }

  function compareDependencies(ids) {
    if (!Array.isArray(ids) || ids.some(id => !groups.some(g => g.id === id))) {
      throw new RangeError("Se requieren grupos identificados en el expediente.");
    }
    const selected = [...new Set(ids)].sort();
    const expected = groups.filter(group => {
      const path = trace(group.id);
      return path.affected && !path.historical;
    }).map(group => group.id).sort();
    const missed = expected.filter(id => !selected.includes(id));
    const extra = selected.filter(id => !expected.includes(id));
    return {expected, selected, missed, extra, correct: missed.length === 0 && extra.length === 0};
  }

  return {groups, scenarios, sources, evaluate, compare, compareDependencies, caseDate, checkMinutes};
});
