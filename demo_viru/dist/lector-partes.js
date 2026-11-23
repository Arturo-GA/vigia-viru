/* Lector de práctica sin dependencias. Solo interpreta un parte breve del tramo ficticio T-01.
 * La similitud entre textos no estima la probabilidad de cierre ni el riesgo crediticio.
 */
(function (root, build) {
  const api = build();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.VigiaLector = api;
})(typeof globalThis === 'object' ? globalThis : this, function () {
  'use strict';
  const vocabulary = {
    closed: [
      'Se interrumpe el paso de vehículos de carga por derrumbe',
      'Se mantiene cerrado el tránsito para camiones',
      'La vía está bloqueada para todo tipo de vehículos',
      'Permanece suspendida la circulación de carga pesada',
      'El tránsito de camiones está interrumpido',
      'Cierre total de la carretera para transporte pesado',
      'Camiones sin paso por deslizamiento',
      'Se prohíbe el tránsito de vehículos de carga'
    ],
    open: [
      'Se restableció el paso de camiones',
      'Está habilitado el tránsito para carga pesada',
      'Se reabrió la vía para todo tipo de vehículos',
      'Se reanuda la circulación de vehículos de carga',
      'Se permite el tránsito de vehículos pesados',
      'Se normalizó el paso de camiones',
      'Tránsito de camiones restablecido tras retirar el material',
      'Reapertura del tramo para los camiones',
      'Hoy quedó restablecido el tránsito de vehículos de carga en los dos sentidos',
      'Permanece abierto el paso para camiones'
    ]
  };
  const examples = {
    open: 'T-01: se ha restablecido el paso de camiones en ambos sentidos.',
    closed: 'T-01: un deslizamiento mantiene bloqueado el tránsito de carga pesada en ambos sentidos.',
    partial: 'T-01: hay paso alternado para vehículos livianos. Falta verificar el tránsito de camiones.'
  };
  function normalize(value) {
    return value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[‐‑‒–—]/g, '-');
  }
  function terms(sentence) {
    const words = normalize(sentence).replace(/\bt\s*-?\s*01\b|\bambos sentidos\b/g, '').match(/[a-z]+/g) || [];
    const terms = new Set();
    for (let index = 0; index < words.length; index++) {
      const word = words[index];
      if (word.length < 3) continue;
      terms.add('w:' + word);
      if (index) terms.add('p:' + words[index-1] + ' ' + word);
      if (word.length > 4) {
        for (let j = 0; j <= word.length - 4; j++) terms.add('g:' + word.slice(j,j+4));
      }
    }
    return terms;
  }
  const training = Object.entries(vocabulary).flatMap(([state, sentences]) =>
    sentences.map(sentence => ({state, tokens: terms(sentence)})));
  const idf = new Map();
  for (const entry of training) {
    for (const token of entry.tokens) idf.set(token,(idf.get(token) || 0) + 1);
  }
  for (const [token, frequency] of idf) idf.set(token, 1 + Math.log((training.length+1)/(frequency+1)));
  function length(tokens) {
    return Math.sqrt(Array.from(tokens).reduce((sum,t) => sum + (idf.get(t) || 1) ** 2, 0));
  }
  for (const entry of training) entry.length = length(entry.tokens);
  function classify(text) {
    const input = terms(text);
    const norm = length(input);
    const scores = {closed: 0, open: 0};
    if (norm) for (const entry of training) {
      let dot = 0;
      for (const token of input) if (entry.tokens.has(token)) dot += idf.get(token) ** 2;
      const similarity = dot / (norm * entry.length);
      scores[entry.state] = Math.max(scores[entry.state], similarity);
    }
    return scores;
  }
  // Solo una afirmación completa y verificable puede levantar o abrir la alerta.
  // Rechazar el enunciado completo evita interpretar una cita negada, un plan o una excepción
  // como si fuera una observación actual. El clasificador por sí solo no efectúa la actualización.
  const traffic = '(?:el (?:paso|transito)|la circulacion)';
  const trucks = '(?:camiones|vehiculos (?:pesados|de carga)|carga pesada|todo tipo de vehiculos|transporte pesado)';
  const load = '(?:(?:de|para|a) (?:los )?)?' + trucks;
  const openWords = '(?:abiert[oa]|habilitad[oa]|restablecid[oa]|reanudad[oa]|normalizad[oa]|reabiert[oa])';
  const closedWords = '(?:bloquead[oa]|cerrad[oa]|interrumpid[oa]|suspendid[oa])';
  const present = '(?:esta|queda|quedo|sigue|permanece|se mantiene)';
  const states = {
    open: [
      'se (?:ha (?:restablecido|reanudado|habilitado|normalizado)|restablecio|restablece|reanudo|reanuda|permite|habilita|habilito|normalizo) '+traffic+' '+load,
      present+' '+openWords+' '+traffic+' '+load,
      traffic+' '+load+' '+present+' '+openWords,
      'se (?:levanto|dejo sin efecto) el cierre (?:total )?(?:al|del) transito '+load
    ],
    closed: [
      '(?:un (?:deslizamiento|huaico|derrumbe) |la autoridad )?mantiene '+closedWords+' '+traffic+' '+load,
      'se (?:ha (?:suspendido|interrumpido)|interrumpe|suspende|prohibe|suspendio|interrumpio) '+traffic+' '+load,
      present+' '+closedWords+' '+traffic+' '+load,
      traffic+' '+load+' '+present+' '+closedWords,
      'cierre total (?:del transito|de la via) '+load
    ]
  };
  for (const name of Object.keys(states)) states[name] = states[name].map(rule =>
    new RegExp('^(?:hoy |actualmente )?' + rule + ' en (?:ambos sentidos|los dos sentidos|ambas direcciones)$'));
  function read(raw) {
    const quote = typeof raw === 'string' ? raw.trim() : '';
    const result = (roadState, reason, canApply=true) => ({roadState, reason, canApply, quote, tramo:'T-01'});
    const t = normalize(quote);
    if (!t || t.length > 420) return result(null,'Escribe un parte breve de hasta 420 caracteres.',false);
    const routes = t.match(/\b[a-z]{1,4}\s*[-]\s*\d+[a-z]?\b/g) || [];
    if (!/\bt\s*-\s*01\b/.test(t) || routes.some(s=>s.replace(/\s/g,'')!=='t-01'))
      return result(null,'El ejercicio admite un solo tramo, identificado como T-01. Este texto queda fuera del expediente.',false);
    if (/\b(ayer|manana|pasado|anteriormente|anoche|hasta ayer|lunes|martes|miercoles|jueves|viernes|sabado|domingo)\b|\d{1,2}:\d{2}|\d{1,2}[/-]\d{1,2}|\b(?:19|20)\d\d\b/.test(t))
      return result(null,'La fecha u hora requiere cotejo. Solo se admite un estado observado en el instante del ejercicio.',false);
    const uncertain = why => result('unverified',why);
    const unrelated = why => result('unverified',why,false);
    if (!/\b(transito|paso|circulacion|cierre|reapertura|via|camion\w*|interrup\w*|bloque\w*|cerrad\w*)\b/.test(t) ||
        /\b(?:no (?:hay|tenemos|se tiene|se tiene disponible|tengo) (?:informacion|datos|reporte|partes|noticias)|sin (?:informacion|datos|reporte))\b/.test(t))
      return unrelated('El texto no aporta una observación sobre el estado de la vía. Se conserva el parte anterior.');
    if (/\b(propon\w*|propuest\w*|solicit\w*|evalu\w*|esper\w*|intenci\w*|posibil\w*|anunciara\w*|plane\w*|planif\w*|podr\w*|estudi\w*|previst\w*|simula\w*|ejercicio|discute\w*|desmient\w*|niega\w*)\b/.test(t))
      return unrelated('Una intención o propuesta no acredita un cambio en la vía. Se conserva el parte anterior.');
    if (/\b(unicamente|salvo|permiso\w*|autorizacion\w*|exclu\w*|especial\w*|limitad\w*|maxim\w*|tonelad\w*|horario\w*|livian\w*|emergencia)\b/.test(t))
      return uncertain('Se cita un alcance limitado. Solo puedes dejar el tramo en revisión después de cotejar el parte.');
    if (/\b(no|sin confirmar|sin verificar|presunt\w*|habria|podri\w*|prev\w*|pronostic\w*|posib\w*|parcial\w*|altern\w*|restring\w*|restric\w*|solo|excepto|livian\w*|peaton\w*|pendiente|estim\w*|program\w*|segun|condicion\w*|si|aparent\w*|quiz\w*|cerrar\w*|reabrir\w*|reanudara\w*|habilitara\w*|permitira\w*|interrumpira\w*|suspendera\w*|bloqueara\w*|desment\w*|descart\w*|falso|simulacro)\b|[¿?]/.test(t))
      return uncertain('El parte incluye una condición, restricción, duda o información pendiente. Hace falta confirmación.');
    if (!/\b(ambos sentidos|los dos sentidos|ambas direcciones)\b/.test(t) ||
        !/\b(camion(?:es)?|carga(?: pesada)?|vehiculos pesados|vehiculos de carga|todo tipo de vehiculos|transporte pesado)\b/.test(t))
      return uncertain('Falta confirmar si el parte cubre la carga y ambos sentidos del tramo.');
    const sentences = t.split(/[.!?;\n]+/).map(s=>s.trim()).filter(Boolean);
    if (sentences.length !== 1) return uncertain('Hay más de una declaración. Verifica cuál describe el estado vigente.');
    const assertion = t.replace(/^(?:en (?:el tramo )?)?t\s*-\s*01\s*[:,—-]?\s*/,'').replace(/[.\s]+$/,'');
    const label = Object.keys(states).find(state => states[state].some(rule => rule.test(assertion)));
    if (!label) return unrelated('La redacción no coincide con una observación completa del formato de práctica. Se conserva la evidencia vigente.');
    const lifted = /^se (?:levanto|dejo sin efecto) el cierre/.test(assertion);
    const scores = classify(lifted ? 'se restableció el paso de camiones' : assertion);
    const other = label === 'closed' ? 'open' : 'closed';
    if (scores[label] < 0.24 || scores[label] - scores[other] < 0.035)
      return uncertain('La frase se parece poco a los ejemplos disponibles o admite dos lecturas. Requiere verificación.');
    return result(label, label==='open' ? 'La frase describe paso habilitado para carga en ambos sentidos.' :
      'La frase describe interrupción para carga en ambos sentidos.');
  }
  return {read, examples, exampleCount:training.length};
});
