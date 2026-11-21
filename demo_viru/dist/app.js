"use strict";
const D = window.VIRU_DATA;
const byId = new Map(D.cases.map(r => [r.id, r]));
const el = id => document.getElementById(id);
const fmt = (x,d=0) => new Intl.NumberFormat("es-PE",{minimumFractionDigits:d,maximumFractionDigits:d}).format(x);
const signed = (x,d=0) => (x>0?"+":"")+fmt(x,d);
const pct = x => fmt(x*100,1)+" %";
const names = {district:"Alerta distrital",stock:"Inventario",model:"Modelo de IA"};
const routeText = {si:"Cruce declarado",no:"Sin cruce declarado",desconocida:"Sin confirmar"};
const markets = {"Mercado Modelo de Virú":"Modelo de Virú","Mercado Zonal Palermo (Ex Mayorista)":"Palermo, Trujillo","Asociación de Comerciantes del Mercado Central de Chao":"Central de Chao"};
const icons={grid:"M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z",compare:"M3 20h18 M6 16v-5 M12 16V4 M18 16V8",growth:"M3 19l6-7 4 3 8-10 M15 5h6v6",layers:"M2 8l10-5 10 5-10 5z M3 12l9 5 9-5 M3 16l9 5 9-5",clock:"M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M12 7v5l3 2",pin:"M12 22s7-8 7-13a7 7 0 1 0-14 0c0 5 7 13 7 13z M12 7a2 2 0 1 0 .01 0",info:"M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z M12 11v6 M12 7v.5",list:"M8 6h13 M8 12h13 M8 18h13 M3 6h1 M3 12h1 M3 18h1",shop:"M4 10v10h16V10 M2 9l2-6h16l2 6q-2 4-5 1-3 3-5 0-3 3-5 0-2 3-5-1z M9 20v-6h6v6",spark:"M12 2l2.3 7.7L22 12l-7.7 2.3L12 22l-2.3-7.7L2 12l7.7-2.3z",check:"M3 12l6 6L21 5",report:"M5 3h10l4 4v14H5z M8 12h8 M8 16h6"};
const icon = name => '<svg aria-hidden="true" class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="'+icons[name]+'"/></svg>';
document.querySelectorAll("[data-icon]").forEach(n=>n.outerHTML=icon(n.dataset.icon));
const state={method:"model",filter:"",selected:null,page:0,tab:"desk",budget:60,shown:"model",log:[],groups:[],impact:{margin:70,communityCost:0,balance:1000000,points:0,cost:5000,base:10247,coverage:60,uplift:10}};
const minutes=6, manualBudget=60;
function diasDeInventario(dias) {
  return dias === 1 ? "1 día" : dias + " días";
}
function score(r){
  const f=[1,r.stock/5,Math.max(0,r.stock-1)/4,Number(r.route==="si"),Number(r.route==="desconocida")];
  const z=f.reduce((s,x,i)=>s+x*D.weights[i],0);
  return 1/(1+Math.exp(-z));
}
function queue(method){
  const priority = r => method==="model"?-score(r):method==="stock"?r.stock:0;
  return [...D.cases].sort((a,b)=>priority(a)-priority(b)||a.tie-b.tie);
}
// El orden solo lee señales visibles. La etiqueta se abre después de simular el turno.
function replay(method,budget){
  const served=[], skipped=[];
  for(const r of queue(method)){
    const end=(served.length+1)*minutes;
    if(end>budget)break;
    if(end>r.deadline){skipped.push(r.id);continue;}
    served.push({id:r.id,end});
  }
  return {...evaluate(served),served,skipped};
}
function evaluate(log){
  let urgent=0,days=0;
  for(const a of log)if(a.end<=byId.get(a.id).deadline){urgent+=D.outcomes[a.id].urgent;days+=D.outcomes[a.id].days;}
  return {urgent,days};
}
const urgentTotal=Object.values(D.outcomes).reduce((n,v)=>n+v.urgent,0);
const groupKey=r=>r.market+"|"+r.route;
const knownActions=["Verificar el despacho con el negocio","Cotizar reposición con el comerciante","Orientar sobre otra necesidad y derivar"];
const storageKey="vigia-viru-turno-v1";
try{
  const saved=JSON.parse(localStorage.getItem(storageKey)||"null");
  if(saved&&Array.isArray(saved.log)&&saved.log.length<=manualBudget/minutes&&saved.log.every((v,i)=>byId.has(v.id)&&v.end===(i+1)*minutes&&knownActions.includes(v.action))&&new Set(saved.log.map(x=>x.id)).size===saved.log.length)state.log=saved.log;
  if(Array.isArray(saved?.groups))state.groups=[...new Set(saved.groups.filter(x=>D.cases.some(r=>groupKey(r)===x)))];
}catch{}
function save(){try{localStorage.setItem(storageKey,JSON.stringify({log:state.log,groups:state.groups}));}catch{}}
function notify(message){el("notice").textContent=message;clearTimeout(notify.timer);notify.timer=setTimeout(()=>el("notice").textContent="",2800);}
function dialog(title,inner){
  el("dialogbody").innerHTML='<div class="dialoghead"><h2>'+title+'</h2><button aria-label="Cerrar" id="closebox">×</button></div>'+inner;
  el("closebox").onclick=()=>el("dialog").close();if(!el("dialog").open)el("dialog").showModal();
}
function header(title,subtitle){return '<header class="viewhead"><div><h1>'+title+'</h1><p>'+subtitle+'</p></div></header>';}
function showTab(id){
  if(!["desk","trial","impact","method"].includes(id))id="desk";
  state.tab=id;
  document.querySelectorAll(".view").forEach(n=>n.hidden=n.id!==id);
  document.querySelectorAll("[data-tab]").forEach(b=>{b.classList.toggle("active",b.dataset.tab===id);if(b.dataset.tab===id)b.setAttribute("aria-current","page");else b.removeAttribute("aria-current");});
  if(id==="desk")desk();else if(id==="trial")trial();else if(id==="impact")impact();else method();
}
function navigate(id){if(location.hash!==("#"+id))location.hash=id;else showTab(id);}
window.addEventListener("hashchange",()=>{showTab(location.hash.slice(1));window.scrollTo(0,0);});
document.querySelectorAll("[data-tab]").forEach(b=>b.onclick=()=>navigate(b.dataset.tab));

// Se rota el trazado real para mostrar el corredor de norte (izquierda) a sur.
function map(){
  const proj=([lon,lat])=>{const dx=(lon+79.027)*.99,dy=lat+8.115;return [87+(dx*.64-dy*.77)*660,113-(dx*.77+dy*.64)*565];};
  const path=pts=>pts.map((p,i)=>(i?"L":"M")+p.map(x=>x.toFixed(1)).join(",")).join(" ");
  const roads=D.roads.map(line=>'<path d="'+path(line.map(proj))+'"/>').join("");
  let contours="";
  for(let i=0;i<32;i++){
    const points=[];for(let x=-12;x<=650;x+=7){const y=i*10-50+13*Math.sin(x/61+i*.13)+19*Math.cos(x/108-i*.12)+7*Math.sin(x/33-i*.09);points.push([x,y]);}
    contours+='<path d="'+path(points)+'"/>';
  }
  const pins=[["Trujillo",[-79.020733,-8.131222],9,-9],["Virú",D.bridge,-8,-13],["Chao",[-78.68015,-8.53622],10,18]];
  const labels=pins.map(([name,coord,ox,oy])=>{const [x,y]=proj(coord);return '<g><circle cx="'+x+'" cy="'+y+'" r="9" fill="#d9eea1" opacity=".19"/><circle cx="'+x+'" cy="'+y+'" r="4.5" fill="#e0f49e" stroke="#163f36" stroke-width="2"/><text x="'+(x+ox)+'" y="'+(y+oy)+'" font-size="13" font-weight="650" fill="#f3f5e2" stroke="#254a40" stroke-width="3" paint-order="stroke">'+name+'</text></g>';}).join("");
  el("mapart").innerHTML='<svg viewBox="0 0 520 200" preserveAspectRatio="none" class="mapcanvas" role="img" aria-label="Trazado de la PE-1N entre Trujillo, Virú y Chao. Fondo esquemático."><defs><pattern id="gr" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0v34" fill="none" stroke="#a8c1a9" opacity=".09"/></pattern></defs><rect width="520" height="200" fill="#21493e"/><g stroke="#97b49b" stroke-width=".65" opacity=".23" fill="none">'+contours+'</g><rect width="520" height="200" fill="url(#gr)"/><g fill="none" stroke="#8aa36d" stroke-width="6.3" opacity=".28">'+roads+'</g><g fill="none" stroke="#d6ea9a" stroke-width="2.0" stroke-linejoin="round">'+roads+'</g>'+labels+'</svg>';
}
const elapsed=()=>state.log.length*minutes;
function pending(){const done=new Set(state.log.map(a=>a.id));return queue(state.method).filter(r=>!done.has(r.id)&&(!state.filter||r.district===state.filter));}
function desk(){
  const rows=pending(), chunk=5;
  state.page=Math.max(0,Math.min(state.page,Math.ceil(rows.length/chunk)-1));
  if(!rows.some(r=>r.id===state.selected))state.selected=rows[state.page*chunk]?.id;
  el("ordering").value=state.method;el("filter").value=state.filter;
  el("pending").textContent=30-state.log.length;el("managed").textContent=state.log.length;
  el("timeleft").textContent=manualBudget-elapsed();el("progress").style.width=(100*(manualBudget-elapsed())/manualBudget)+"%";
  el("qcount").textContent=rows.length+" negocios";
  el("queue").innerHTML=rows.slice(state.page*chunk,(state.page+1)*chunk).map(r=>
    '<button class="row '+(r.id===state.selected?"current":"")+'" data-case="'+r.id+'" aria-pressed="'+(r.id===state.selected)+'"><span class="avatar">'+icon("shop")+'</span><span><strong>'+r.sector+' · '+r.id+'</strong><small>'+r.district+' · '+diasDeInventario(r.stock)+' de reserva</small></span><span class="rowend"><b>Min '+r.deadline+'</b><small>'+(elapsed()+6>r.deadline?"Plazo vencido":"Límite")+'</small></span></button>').join("")||'<p class="empty">Sin casos pendientes para este filtro.</p>';
  el("page").textContent=rows.length?"Página "+(state.page+1)+" de "+Math.ceil(rows.length/chunk):"0 casos";el("prev").disabled=state.page===0;el("next").disabled=(state.page+1)*chunk>=rows.length;
  el("queue").querySelectorAll("[data-case]").forEach(b=>b.onclick=()=>{state.selected=b.dataset.case;desk();if(matchMedia("(max-width:650px)").matches)el("detail").scrollIntoView({behavior:"smooth",block:"start"});});
  detail();
}
function detail(){
  const r=byId.get(state.selected);
  if(!r){el("detail").innerHTML="<h2>Ficha del negocio</h2><p class='copy'>Selecciona un caso pendiente.</p>";return;}
  const peers=D.cases.filter(p=>groupKey(p)===groupKey(r));const checked=state.groups.includes(groupKey(r));
  const expl=state.method==="model"?pct(score(r))+" de probabilidad estimada de faltante evitable en el simulador. Usa reserva y cruce declarado.":
    state.method==="stock"?"Primero se atiende a quienes declaran menos días de inventario.":"Los tres distritos comparten el aviso. El orden de desempate quedó fijado antes del ensayo.";
  el("detail").innerHTML='<div class="detailhead"><span class="eyebrow">FICHA DEL NEGOCIO</span><span class="smallcode">'+r.id+'</span></div><h2>'+r.sector+'</h2><p class="sub">'+icon("pin")+' '+r.district+' · Negocio simulado</p><div class="facts">'+
    [["Inventario",diasDeInventario(r.stock)+" de venta"],["Mercado de origen",markets[r.market]],["Ruta",routeText[r.route]],["Completar antes de","Minuto "+r.deadline]].map(([k,v])=>'<div class="fact"><span>'+k+'</span><b>'+v+'</b></div>').join("")+'</div>'+
    '<div class="evidence"><strong>'+icon(state.method==="model"?"spark":"list")+' '+names[state.method]+'</strong><p>'+expl+'</p></div><p class="bodycopy">'+peers.length+' negocios declaran este origen y condición de cruce. '+(checked?"El grupo tiene una nota de revisión.":"Confirma si comparten el despacho.")+'</p>'+
    '<button class="quiet" id="groupBtn">'+(checked?"Consultar nota del grupo":"Revisar grupo de origen")+'</button><button class="button" id="attend" '+(elapsed()+minutes>manualBudget?"disabled":"")+'>'+icon("check")+'Registrar atención · 6 min</button>';
  el("groupBtn").onclick=()=>{dialog("Grupo de origen",'<p class="copy">'+markets[r.market]+' · '+routeText[r.route]+'.</p><p class="copy">'+peers.map(p=>p.id).join(" · ")+'</p><p class="copy">Compartir mercado y cruce es una pista. Solo una confirmación de proveedor permitiría coordinar una gestión conjunta. Esta nota de la demo no completa atenciones ni reduce el reloj.</p><button class="button" id="noteGroup">'+(checked?"Cerrar nota":"Anotar revisión simulada")+'</button>');el("noteGroup").onclick=()=>{if(!checked)state.groups.push(groupKey(r));save();el("dialog").close();desk();};};
  el("attend").onclick=()=>{dialog("Registrar atención",'<p class="copy">'+r.id+' · '+r.sector+' de '+r.district+'. La gestión terminará en el minuto '+(elapsed()+minutes)+'; su límite es '+r.deadline+'.</p><label>Acción del asesor<select id="action">'+knownActions.map(a=>'<option>'+a+'</option>').join("")+'</select></label><p class="copy">La acción documenta la gestión. El ensayo usa el mismo efecto simulado de contacto para las tres acciones.</p><button class="button" id="confirm">Confirmar atención</button>');el("confirm").onclick=()=>{if(state.log.some(a=>a.id===r.id)||elapsed()+minutes>manualBudget)return;state.log.push({id:r.id,end:elapsed()+minutes,action:el("action").value});save();el("dialog").close();desk();notify("Atención registrada · "+r.id);};};
}
el("ordering").onchange=e=>{state.method=e.target.value;state.page=0;state.selected=null;desk();};
el("filter").onchange=e=>{state.filter=e.target.value;state.page=0;state.selected=null;desk();};
for(const [id,by] of [["prev",-1],["next",1]])el(id).onclick=()=>{state.page+=by;state.selected=null;desk();};
el("guide").onclick=()=>dialog("Tu primera llamada",`<div class="stack">
  <p class="copy"><strong>Empieza por Verduras · V19.</strong> Un día de reserva significa que le queda mercadería para un día de ventas si el pedido se retrasa. Su proveedor está en Palermo y el comerciante declara que la entrega cruza el puente de Virú.</p>
  <p class="copy"><strong>¿Hasta cuándo puede actuar?</strong> La gestión debe terminar como máximo en el minuto 30 del turno. Cada atención confirmada consume seis minutos simulados. Leer fichas y cambiar el orden deja el reloj igual.</p>
  <p class="copy"><strong>Prueba los dos órdenes.</strong> En «Priorizar por», cambia de «Modelo de IA» a «Alerta distrital». Abre «Ensayo comparativo» para ver quién recibe a tiempo una llamada bajo cada criterio.</p>
  <p class="copy"><a href="https://github.com/Arturo-GA/vigia-viru/blob/main/docs/V19.md" target="_blank" rel="noopener">Guía de las cuatro pantallas</a></p>
  <button id="gotoTrial" class="button">Ver el ensayo</button></div>`);
el("dialog").addEventListener("click",e=>{if(e.target.id==="gotoTrial"){el("dialog").close();navigate("trial");}});
el("logbtn").onclick=()=>{const scoreManual=evaluate(state.log);dialog("Registro del turno",'<p class="copy">'+state.log.length+' gestiones · '+elapsed()+' minutos. Urgencias simuladas atendidas a tiempo: '+scoreManual.urgent+' de '+urgentTotal+'.</p>'+(state.log.map(a=>'<div class="fact"><b>'+a.id+' · min '+a.end+'</b><span>'+a.action+'</span></div>').join("")||'<p class="empty">El registro está vacío.</p>')+(state.log.length||state.groups.length?'<button class="button ghost" id="reset">Reiniciar mi turno</button>':""));if(el("reset"))el("reset").onclick=()=>{dialog("Reiniciar este turno",'<p class="copy">Se borrarán las gestiones y notas de esta demo en este navegador.</p><button class="button" id="yesreset">Reiniciar</button>');el("yesreset").onclick=()=>{state.log=[];state.groups=[];state.page=0;state.selected=null;save();el("dialog").close();desk();};};};

function trial(){
  const budget=state.budget, data=Object.fromEntries(Object.keys(names).map(m=>[m,replay(m,budget)])), means=D.benchmark[budget], focus=data[state.shown];
  const methods=Object.keys(names);
  el("trial").innerHTML=header("Ensayo comparativo","Mismos 30 negocios, mismos plazos y seis minutos por gestión. Solo cambia el orden.")+
   '<div class="fullrow"><h2>Urgencias atendidas a tiempo</h2><div class="seg" aria-label="Duración del ensayo">'+[30,60,90].map(n=>'<button data-time="'+n+'" aria-pressed="'+(budget===n)+'" class="'+(budget===n?"active":"")+'">'+n+' min</button>').join("")+'</div></div><div class="metrics">'+methods.map(m=>'<div class="metric '+(m==="model"?"active":"")+'"><small>'+names[m]+'</small><strong>'+data[m].urgent+' / '+urgentTotal+'</strong><p>'+data[m].served.length+' gestiones · '+(data[m].days===1?"1 día-negocio protegido":data[m].days+" días-negocio protegidos")+'</p></div>').join("")+'</div>'+
   '<div class="two"><article class="panel"><span class="eyebrow">PRUEBA FUERA DE ENTRENAMIENTO</span><h2>Promedio en 500 cohortes</h2><p class="copy">Urgentes atendidos por turno de '+budget+' minutos. Cada cohorte tiene 30 negocios sintéticos distintos.</p>'+methods.map(m=>'<div class="barrow"><span>'+names[m]+'</span><div class="bar '+m+'"><i style="width:'+100*means[m]/Math.max(...methods.map(k=>means[k]))+'%"></i></div><b>'+fmt(means[m],2)+'</b></div>').join("")+'</article>'+
   '<article class="panel"><span class="eyebrow">COMPARACIÓN POR PARES</span><h2>¿Cuándo mejora el modelo?</h2>'+["district","stock"].map(k=>'<div class="evidence"><strong>Frente a '+names[k].toLowerCase()+'</strong><p>Gana '+pct(means[k+"Win"]||0)+' · Empata '+pct(means[k+"Tie"]||0)+' · Pierde '+pct(means[k+"Loss"]||0)+'.</p></div>').join("")+'</article></div>'+
   '<article class="panel"><div class="fullrow"><h2>Auditar el orden de atención</h2><div class="seg">'+methods.map(m=>'<button data-schedule="'+m+'" class="'+(state.shown===m?"active":"")+'" aria-pressed="'+(state.shown===m)+'">'+names[m]+'</button>').join("")+'</div></div><p class="copy">Un caso cuenta si el contacto evitaría el faltante y termina antes o en su minuto límite.</p><div class="tablebox"><table><thead><tr><th>Orden</th><th>Negocio</th><th>Fin</th><th>Límite</th><th>Urgencia atendida</th></tr></thead><tbody>'+focus.served.map((a,i)=>'<tr><td>'+String(i+1).padStart(2,"0")+'</td><td>'+a.id+' · '+byId.get(a.id).sector+'</td><td>Min '+a.end+'</td><td>Min '+byId.get(a.id).deadline+'</td><td class="'+(D.outcomes[a.id].urgent?"yes":"")+'">'+(D.outcomes[a.id].urgent?"Sí":"—")+'</td></tr>').join("")+'</tbody></table></div><p class="copy">Urgencias omitidas: '+Object.keys(D.outcomes).filter(k=>D.outcomes[k].urgent&&!focus.served.some(a=>a.id===k)).join(", ") +'. Casos descartados por plazo vencido antes de completar el turno: '+(focus.skipped.join(", ")||"ninguno")+'.</p></article>';
  el("trial").querySelectorAll("[data-time]").forEach(b=>b.onclick=()=>{state.budget=Number(b.dataset.time);trial();});
  el("trial").querySelectorAll("[data-schedule]").forEach(b=>b.onclick=()=>{state.shown=b.dataset.schedule;trial();});
}

const impactFields={margin:["Margen por día-negocio (S/)",0,100000,1],communityCost:["Costo extra para negocios (S/)",0,1000000,1],balance:["Saldo expuesto (S/)",0,10000000000,1000],points:["Pérdida neta evitada (puntos básicos)",-10000,10000,1],cost:["Costo del episodio (S/)",0,100000000,1],base:["Negocios afectados en el episodio",0,1000000,1],coverage:["Cobertura entre afectados (%)",0,100,1],uplift:["Mejora en atención (puntos porcentuales)",-100,100,1]};
function inputs(keys){return '<div class="inputgrid">'+keys.map(k=>{const [label,min,max,step]=impactFields[k];return '<label>'+label+'<input type="number" id="val-'+k+'" data-input="'+k+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+state.impact[k]+'"></label>';}).join("")+'</div>';}
function impact(){
  el("impact").innerHTML=header("Impacto y escala","Explora cuánto cambiaría el resultado para los negocios, las comunidades y la Caja.")+
   '<div class="two"><article class="panel"><span class="eyebrow">COMUNIDAD · ENSAYO DE VIRÚ</span><h2>Margen que conservarían los negocios</h2><p class="copy">Días de faltante evitados por la IA por encima de la alerta distrital, multiplicados por el margen diario, menos el costo extra asumido por los comerciantes.</p>'+inputs(["margin","communityCost"])+'<div class="figure" id="communitySum"></div><p class="copy" id="communityDetail"></p></article>'+
   '<article class="panel"><span class="eyebrow">CAJA TRUJILLO · ESCENARIO</span><h2>Valor financiero para la Caja</h2><p class="copy">Ahorro por menor pérdida crediticia sobre el saldo expuesto, menos el costo de activar el servicio. Un punto básico equivale a 0,01 %.</p>'+inputs(["balance","points","cost"])+'<div class="figure" id="bankSum"></div><p class="copy" id="bankDetail"></p></article></div>'+
   '<article class="panel sectiongap"><span class="eyebrow">CRECIMIENTO REGIONAL · POR EPISODIO</span><h2>Negocios adicionales con ayuda a tiempo</h2><p class="copy">Parte de los 10.247 clientes empresariales afectados que la Caja reportó en 2017. Ajusta el tamaño del evento, la cobertura y el aumento de atención oportuna frente a la operación habitual. Cada negocio cuenta una sola vez.</p>'+inputs(["base","coverage","uplift"])+'<div class="figure" id="growthSum"></div><p class="copy" id="growthDetail"></p><p class="copy"><a target="_blank" rel="noopener" href="https://elcomercio.pe/economia/caja-trujillo-16-000-clientes-han-reprogramado-creditos-422727-noticia/">Declaraciones de Caja Trujillo en 2017</a></p></article>'+
   '<article class="panel sectiongap"><h2>Qué validaría antes de ampliar</h2><p class="copy">Repetir el ensayo en un mercado inundado de Chiclayo y en un corredor de Piura. Comparar con la atención habitual las acciones terminadas antes del plazo por hora de asesor. Medir margen y días de cierre con comerciantes, y pérdida crediticia neta de recuperaciones y costo de atención a 30, 60 y 90 días con agencias comparables. La captación requiere medir altas voluntarias y clientes activos a 90 días por separado.</p></article>';
  el("impact").querySelectorAll("[data-input]").forEach(n=>n.oninput=()=>{const k=n.dataset.input;const [,min,max]=impactFields[k];const x=n.valueAsNumber;state.impact[k]=Number.isFinite(x)&&x>=min&&x<=max?x:null;n.setAttribute("aria-invalid",String(state.impact[k]===null));updateImpact();});
  updateImpact();
}
function updateImpact(){
  const s=state.impact,b=state.budget,m=replay("model",b),a=replay("district",b),days=m.days-a.days;
  const all=(...keys)=>keys.every(k=>Number.isFinite(s[k]));
  const cash=x=>"S/ "+fmt(x,2);
  el("communitySum").textContent=all("margin","communityCost")?cash(days*s.margin-s.communityCost):"Revisa los importes";
  el("communityDetail").textContent="Turno de "+b+" min: "+m.days+" días-negocio con IA y "+a.days+" con la alerta. Diferencia: "+signed(days)+". Margen y costos son supuestos; no se midieron ventas.";
  el("bankSum").textContent=all("balance","points","cost")?cash(s.balance*s.points/10000-s.cost):"Revisa los importes";
  el("bankDetail").textContent=all("balance","cost")&&s.balance>0?"Equilibrio: "+fmt(10000*s.cost/s.balance,2)+" puntos básicos de pérdida neta evitada. Ninguna reducción crediticia ha sido demostrada en este ensayo.":"Se necesita un saldo expuesto positivo para calcular el umbral.";
  const reached=s.base*s.coverage/100;
  el("growthSum").textContent=all("base","coverage","uplift")?signed(Math.round(reached*s.uplift/100))+" negocios":"Revisa los supuestos";
  el("growthDetail").textContent=all("base","coverage")?fmt(reached)+" alcanzados. "+(reached>=1000?"Para llegar a 1.000 adicionales se requieren "+fmt(Math.ceil(100000/reached*10)/10,1)+" puntos de mejora.":"El alcance total es inferior a 1.000.")+" Escenario regional; la tasa de Virú no se extrapola.":"Introduce un tamaño y una cobertura válidos.";
}
function method(){
  el("method").innerHTML=header("Modelo y fuentes","Qué calcula la IA, qué sabe el asesor y qué se ha simulado.")+
   '<div class="two"><article class="panel stack"><span class="eyebrow">INFERENCIA LOCAL</span><h2>La IA ordena la cola</h2><p class="copy">Una regresión logística estima la probabilidad de que contactar a tiempo evite un faltante completo. Se entrenó con 30.000 comercios sintéticos del escenario de interrupción de tres días. Para cada ficha, el modelo calcula la puntuación en el navegador.</p><p class="copy">Solo recibe días de reserva y declaración de cruce. El plazo se usa después como condición de factibilidad común a los tres métodos. Las etiquetas, demoras reales del simulador e identificadores no entran al modelo. Agrupar por mercado y registrar gestiones son reglas del sistema.</p><details><summary>Variables y coeficientes</summary><div class="tablebox"><table><thead><tr><th>Variable</th><th>Peso</th></tr></thead><tbody>'+["Intercepto","Reserva / 5","Máximo(0, reserva − 1) / 4","Cruce declarado","Cruce desconocido"].map((v,i)=>'<tr><td>'+v+'</td><td>'+fmt(D.weights[i],3)+'</td></tr>').join("")+'</tbody></table></div><p class="copy">Los pesos forman una suma que se transforma en probabilidad con la función logística. Es una estimación del simulador, sin calibración con clientes reales.</p></details></article>'+
   '<article class="panel stack"><span class="eyebrow">DISEÑO DE LA PRUEBA</span><h2>Una comparación bajo el mismo reloj</h2><p class="copy">Diez negocios por distrito en Chao, Virú y Trujillo. Se conserva la cohorte publicada con semilla 20170314 y sus cuatro faltantes evitables. En esta demo, cada gestión dura seis minutos y cada negocio recibe un plazo operativo ficticio de 18 a 90 minutos, independiente de la urgencia.</p><p class="copy">Las tres colas saltan un caso cuando ya no pueden terminar antes de su límite. Las predicciones se fijan antes de abrir los resultados. Los empates usan el mismo orden en todos los métodos.</p><p class="copy">Se compararon 500 cohortes independientes del ajuste, generadas con el mismo simulador. Este contraste prueba el orden de atención bajo esos supuestos; medir el efecto de un asesor requiere una prueba de campo.</p></article></div>'+
   '<article class="panel sectiongap"><h2>Evidencia y supuestos</h2><p class="copy">El aviso y el corredor vial tienen fuentes públicas. Los comercios, los accesos de despacho, sus respuestas, las ventanas y el efecto de una gestión pertenecen al ensayo. El mapa rota el trazado de la PE-1N para mostrar el corredor; el fondo es ilustrativo. La caída del puente se documentó después del aviso y no se usa como señal anticipada.</p><ul class="source">'+
   [["SENAMHI · aviso 036 del 14 de marzo de 2017","https://www.senamhi.gob.pe/?a=2017&b=036&c=022&d=SENA&p=avisos-detalle-historico"],["Provías · eje de la Panamericana Norte","https://gis.proviasdes.gob.pe/server/rest/services/Mapa_Interv_GMS_3_MIL1/MapServer/5"],["INEI · Directorio Nacional de Mercados de Abastos","https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf"],["Defensoría del Pueblo · gestión del riesgo en concesiones viales","https://www.defensoria.gob.pe/wp-content/uploads/2018/11/Informe-Defensorial-N%C2%B0-178-La-gesti%C3%B3n-de-riesgos-en-las-concesiones-viales-Lecciones-del-fen%C3%B3meno-El-Ni%C3%B1o-Costero.pdf"],["Caja Trujillo · volumen histórico de clientes afectados","https://elcomercio.pe/economia/caja-trujillo-16-000-clientes-han-reprogramado-creditos-422727-noticia/"]].map(([name,url])=>'<li><a target="_blank" rel="noopener" href="'+url+'">'+name+'</a></li>').join("")+'</ul></article>';
}
map();showTab(location.hash.slice(1));
