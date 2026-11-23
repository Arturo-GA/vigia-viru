(() => {
  'use strict';
  const {modelo}=window.VIGIA_DATA;
  const {evaluar,planificar,escenarios,horas}=window.VIGIA_MOTOR;
  let mercados=structuredClone(window.VIGIA_DATA.mercados);
  const $=id=>document.getElementById(id);
  const format=new Intl.NumberFormat('es-PE',{maximumFractionDigits:2});
  const n=x=>format.format(Math.abs(x)<.000001?0:x);
  const sol=x=>'S/ '+n(x);
  const pct=x=>n(100*x)+' %';
  const principal={las:'almacen',modelo:'estantes',balta:'barrera'};
  const actividad={
    almacen:'Reservar transporte, capacidad y custodia para mover los lotes antes de que se interrumpa el acceso.',
    estantes:'Elevar inventario vulnerable en los puestos. Confirmar altura de protección, carga y plazo de instalación.',
    barrera:'Proteger un acceso compartido con una barrera desmontable. Verificar drenaje, evacuación y permiso técnico.'
  };
  const altFoto={almacen:'Mercadería en un almacén compartido',estantes:'Mercadería en estantes elevados',barrera:'Barrera desmontable en un acceso'};
  const hipotesis={
    base:'La Caja paga la protección para que sus clientes puedan seguir vendiendo y pagando sus préstamos.',
    compras:'Si los comerciantes compran más mercadería, se estima cuánto ganaría la Caja por financiar parte de ese pedido.',
    proveedor:'Una empresa que abastece o presta servicios al mercado ayuda a pagar la protección.',
    ambos:'Se combinan el crédito para pedidos adicionales y la parte de la protección que paga el proveedor.'
  };
  const campos={compras:'compras',financiado:'financiado',meses:'meses',margen:'margen',aporte:'aporte',inversion:'inversion',quote:'costo'};
  const pop=id=>mercados.find(m=>m.id===id);
  const med=(m,id)=>m.medidas.find(a=>a.id===id);
  const inicial=()=>({id:'las',medida:'almacen',caso:'base',cerca:false,cliente:null,presupuesto:1200,plazo:48,sedes:10,fijo:12000,q:Object.fromEntries(mercados.map(m=>[m.id,m.q]))});
  let estado=inicial();
  let vistaDibujada='';
  const planes={};
  const fechaComite = '2026-11-24';
  const cartas = {
    pendiente: {firma:false, fin:'2026-11-26', importe:1100, cita:'Borrador sujeto a firma. Proponemos aportar S/ 1 100 a la instalación de la barrera en José Balta hasta el 26 de noviembre.'},
    vigente: {firma:true, fin:'2026-11-26', importe:1100, cita:'Carta firmada. Nos comprometemos a pagar S/ 1 100 de la barrera en José Balta si la Caja acepta hasta el 26 de noviembre inclusive.'},
    vencida: {firma:true, fin:'2026-11-23', importe:1100, cita:'Carta firmada. Cubriremos S/ 1 100 de la barrera en José Balta si la Caja acepta hasta el 23 de noviembre inclusive.'}
  };
  function revisarCarta() {
    const carta = cartas[$('carta').value];
    let motivo = 'La carta está firmada, vigente y cotejada.';
    if (!carta.firma) motivo = 'Falta la firma del proveedor.';
    else if (carta.fin < fechaComite) motivo = 'El compromiso venció antes de la reunión.';
    else if (!$('cotejo').checked) motivo = 'Falta cotejar el texto de la carta.';
    const aceptable = carta.firma && carta.fin >= fechaComite && $('cotejo').checked;
    const sedes = structuredClone(window.VIGIA_DATA.mercados);
    const barrera = med(sedes.find(m => m.id === 'balta'), 'barrera');
    barrera.aporte = aceptable ? carta.importe : 0;
    const riesgo = Object.fromEntries(sedes.map(m => [m.id, m.q]));
    const plan = planificar(sedes, riesgo, estado.presupuesto, modelo, escenarios.proveedor, estado.plazo);
    const seleccion = plan.lista.map(p => pop(p.mercado).nombre + ' · ' + med(pop(p.mercado),p.medida).nombre);
    $('citaCarta').textContent = '«' + carta.cita + '»';
    $('revisionCarta').textContent = motivo + ' Aporte admitido para comparar: ' + sol(barrera.aporte) + '.';
    $('planCarta').textContent = 'Con esta evidencia: ' + (seleccion.join(' y ') || 'reservar presupuesto') + '. Gasto de la Caja: ' + sol(plan.costo) + '. Beneficio neto esperado: ' + sol(plan.neto) + '.';
  }
  $('carta').onchange = () => { $('cotejo').checked = false; revisarCarta(); };
  $('cotejo').onchange = revisarCarta;
  const option=(value,name)=>new Option(name,value);
  for(const m of mercados)$('market').add(option(m.id,m.nombre+' · '+m.sector));
  for(const [id,caso] of Object.entries(escenarios)){
    const b=document.createElement('button');
    b.type='button';b.dataset.case=id;
    b.innerHTML='<strong>'+caso.nombre+'</strong><span class="caseMeaning">'+hipotesis[id]+'</span><span class="winner"></span><span class="amount"></span>';
    b.addEventListener('click',()=>{estado.caso=id;const first=planes[id].lista[0];if(first)enfocar(first.mercado,first.medida);render()});
    $('cases').append(b);
  }
  function enfocar(id,medida=principal[id]){
    estado.id=id;estado.medida=medida;estado.cliente=null;
  }
  function verMapa(){
    const m=pop(estado.id),key=[m.id,estado.cerca,estado.cliente].join('/');
    if(vistaDibujada===key)return;
    vistaDibujada=key;
    window.VIGIA_RENDER_MAP(mercados,m.id,estado.cerca,estado.cliente,(id,cerca=true)=>{enfocar(id);estado.cerca=cerca;render()},id=>{estado.cliente=id;verMapa()});
    $('zoom').textContent=estado.cerca?'Ver ambos territorios':'Acercar mercado';
    const cliente=m.clientes.find(b=>b.id===estado.cliente);
    $('mapinfo').textContent=cliente?cliente.id+' · '+cliente.giro+' · Saldo ficticio '+sol(cliente.saldo):m.puestos+' puestos censados en 2016 · '+m.clientes.length+' clientes ficticios · '+sol(m.saldo)+' de saldo simulado.';
  }
  function actualizarPlanes(){
    for(const b of $('cases').children){
      const id=b.dataset.case;
      const plan=planificar(mercados,estado.q,estado.presupuesto,modelo,escenarios[id],estado.plazo);
      planes[id]=plan;
      b.setAttribute('aria-pressed',String(id===estado.caso));
      b.querySelector('.winner').textContent=plan.lista.map(p=>pop(p.mercado).nombre).join(' + ')||'Reservar presupuesto';
      b.querySelector('.amount').textContent=sol(plan.neto)+' netos';
    }
    const plan=planes[estado.caso];
    const botones=plan.lista.map(p=>'<button class="planlink" data-market="'+p.mercado+'" data-measure="'+p.medida+'">'+pop(p.mercado).nombre+' · '+med(pop(p.mercado),p.medida).nombre+'</button>');
    const personas=plan.lista.reduce((s,p)=>s+pop(p.mercado).comerciantes,0);
    $('plan').innerHTML='<small>Plan recomendado · '+escenarios[estado.caso].nombre+'</small><strong>'+(botones.join(' + ')||'Reservar presupuesto')+'</strong>'+sol(plan.costo)+' a cargo de la Caja · '+sol(plan.neto)+' netos en 12 meses · '+personas+' participantes simulados';
    return plan;
  }
  function importe(id,value){if(document.activeElement!==$(id))$(id).value=value}
  function ficha(m,a,e,plan){
    const elegida=plan.lista.some(p=>p.mercado===m.id&&p.medida===a.id);
    $('market').value=m.id;
    if($('measure').dataset.market!==m.id){
      $('measure').replaceChildren(...m.medidas.map(x=>option(x.id,x.nombre)));$('measure').dataset.market=m.id;
    }
    $('measure').value=a.id;
    $('recMarket').textContent=m.sector+' / '+m.nombre;
    $('detailMarket').textContent=m.nombre+' / '+escenarios[estado.caso].nombre;
    $('recName').textContent=a.nombre;$('recCopy').textContent=actividad[a.id];
    $('recCost').textContent=sol(a.costo);$('recBank').textContent=sol(e.costo);$('recTime').textContent=horas[a.id]+' horas';
    $('recStatus').textContent=elegida?'Incluida en el plan actual':horas[a.id]>estado.plazo?'Supera el plazo disponible':e.costo>estado.presupuesto?'Supera el presupuesto de la Caja':'Alternativa fuera del plan actual';
    if($('photo').dataset.id!==a.id){$('photo').src=window.VIGIA_IMAGES?.[a.id]||'media/'+a.id+'.jpg';$('photo').alt=altFoto[a.id];$('photo').dataset.id=a.id}
    for(const [id,key] of Object.entries(campos))importe(id,a[key]);
    $('prob').value=Math.round(estado.q[m.id]*100);$('probOut').textContent=pct(estado.q[m.id]);
    $('editHint').textContent='Editas '+a.nombre+' en '+m.nombre+'. Las cuatro tarjetas se recalculan. '+hipotesis[estado.caso];
  }
  function cuentas(m,a,e){
    const metric=(label,value,note,cls='')=>'<div class="metric '+cls+'"><small>'+label+'</small><b>'+sol(value)+'</b><span>'+note+'</span></div>';
    $('results').innerHTML='<div class="metrics">'+metric('Pérdida crediticia evitada',e.bruto,'Dinero prestado que la Caja espera dejar de perder. Perdería '+sol(e.sin)+' sin protección y '+sol(e.con)+' con ella.')+metric('Margen del crédito nuevo',e.margen,'Lo que le quedaría a la Caja tras cubrir los costos y riesgos de financiar los pedidos adicionales.')+metric('Beneficio neto de la Caja',e.neto,'En 12 meses: '+sol(e.bruto)+' de pérdida evitada + '+sol(e.margen)+' de margen − '+sol(e.costo)+' que paga la Caja.','gain')+'</div>'+
      '<p class="community"><b>Comerciantes.</b> Se conservaría mercadería por un valor esperado de '+sol(e.stockSin-e.stockCon)+' entre '+m.comerciantes+' participantes. Compras adicionales bajo este escenario: '+sol(e.compras)+'.</p>'+
      '<p class="community"><b>Proveedor.</b> '+sol(e.aporte)+' aplicados al precio y '+sol(e.inversion)+' de inversión externa adicional. Esta última se informa por separado.</p>';
    const q=estado.q[m.id];
    const umbral=e.umbral===null?'no se puede calcular con esta eficacia':e.umbral>1?'no se alcanza ni al 100 %':pct(e.umbral);
    $('math').innerHTML='<p>Saldo expuesto '+sol(m.saldo)+' × fracción irrecuperable '+pct(m.lgd)+' × probabilidad media de impago. Con '+pct(q)+' de riesgo local, se ponderan el impago base ('+pct(m.pd)+') y el impago si hay inundación ('+pct(e.pdSin)+' sin medida, '+pct(e.pdCon)+' con medida).</p>'+
      '<p>Sin prevención la Caja perdería '+sol(e.sin)+'. Con prevención: '+sol(e.con)+' de pérdida crediticia + '+sol(e.costo)+' de gasto propio = '+sol(e.total)+' antes de ingresos nuevos. El margen adicional sería '+sol(e.margen)+'.</p>'+
      '<p>Compras adicionales activas '+sol(e.compras)+' × '+n(a.financiado)+' % financiado × '+n(a.meses)+'/12 meses × '+n(a.margen)+' % de margen anual = '+sol(e.margen)+'. El aporte al precio se descuenta una sola vez. Manteniendo estos supuestos, el umbral de probabilidad para cubrir la medida es '+umbral+'.</p>';
  }
  function tabla(plan){
    const rows=[];
    for(const m of mercados){
      const sorted=m.medidas.map(a=>({a,e:evaluar(m,a,estado.q[m.id],modelo,escenarios[estado.caso])})).sort((l,r)=>r.e.neto-l.e.neto);
      for(const {a,e} of sorted){
        const elegida=plan.lista.some(p=>p.mercado===m.id&&p.medida===a.id);
        const status=elegida?'Elegida':horas[a.id]>estado.plazo?'Fuera de plazo':e.costo>estado.presupuesto?'Excede fondos':'—';
        rows.push('<tr class="'+(elegida?'chosen':'')+'"><td><button class="rowbtn" data-market="'+m.id+'" data-measure="'+a.id+'">'+a.nombre+'</button><small>'+m.nombre+'</small></td>'+[e.bruto,e.margen,e.aporte,e.costo,e.neto].map(v=>'<td>'+sol(v)+'</td>').join('')+'<td>'+status+'</td></tr>');
      }
    }
    $('alternatives').innerHTML=rows.join('');
  }
  function escala(m,a,e){
    $('scaleContext').textContent='Si se replicara '+a.nombre.toLowerCase()+' de '+m.nombre+' en sedes idénticas, con el escenario «'+escenarios[estado.caso].nombre+'». El costo común se paga una sola vez. Esta proyección se calcula aparte del presupuesto de la selección.';
    const neto=estado.sedes*e.neto-estado.fijo;
    const costo=estado.sedes*e.costo+estado.fijo;
    $('scaleOut').innerHTML='La Caja necesitaría <b>'+sol(costo)+'</b> para la campaña. Pérdidas crediticias evitadas: '+sol(estado.sedes*e.bruto)+'. Margen nuevo: '+sol(estado.sedes*e.margen)+'. <b>'+(neto<-1e-7?'Faltarían '+sol(-neto)+' para cubrirla.':'Resultado neto: '+sol(neto)+'.')+'</b>';
  }
  function render(){
    const plan=actualizarPlanes(),m=pop(estado.id),a=med(m,estado.medida);
    const e=evaluar(m,a,estado.q[m.id],modelo,escenarios[estado.caso]);
    ficha(m,a,e,plan);cuentas(m,a,e);tabla(plan);escala(m,a,e);verMapa();revisarCarta();
  }
  function numeric(id,actualizar,leer){
    const el=$(id);
    el.required=true;
    const aviso=document.createElement('small');
    aviso.id=id+'-aviso';
    aviso.className='field-error';
    aviso.setAttribute('role','status');
    el.closest('label').append(aviso);
    el.setAttribute('aria-describedby',aviso.id);
    el.addEventListener('input',()=>{
      const valido=el.validity.valid && Number.isFinite(el.valueAsNumber);
      el.setAttribute('aria-invalid',String(!valido));
      aviso.textContent=valido?'':'Ingresa un valor entre '+el.min+' y '+el.max+'. El cálculo conserva el último valor válido.';
      if(valido){actualizar(el.valueAsNumber);render()}
    });
    el.addEventListener('blur',()=>{
      el.value=leer();
      el.removeAttribute('aria-invalid');
      aviso.textContent='';
    });
  }
  for(const [id,key] of Object.entries(campos)){
    const medida=()=>med(pop(estado.id),estado.medida);
    numeric(id,v=>{medida()[key]=v},()=>medida()[key]);
  }
  numeric('budget',v=>estado.presupuesto=v,()=>estado.presupuesto);
  numeric('fixed',v=>estado.fijo=v,()=>estado.fijo);
  numeric('sites',v=>estado.sedes=v,()=>estado.sedes);
  $('hours').onchange=e=>{estado.plazo=Number(e.target.value);render()};
  $('prob').oninput=e=>{estado.q[estado.id]=Number(e.target.value)/100;render()};
  $('market').onchange=e=>{enfocar(e.target.value);estado.cerca=true;render()};
  $('measure').onchange=e=>{estado.medida=e.target.value;render()};
  $('zoom').onclick=()=>{estado.cerca=!estado.cerca;estado.cliente=null;verMapa()};
  function explorar(ev){const b=ev.target.closest('[data-measure]');if(b){enfocar(b.dataset.market,b.dataset.measure);render();$('detalle').scrollIntoView()}}
  $('alternatives').onclick=explorar;$('plan').onclick=explorar;
  $('reset').onclick=()=>{mercados=structuredClone(window.VIGIA_DATA.mercados);estado=inicial();vistaDibujada='';$('budget').value=1200;$('hours').value=48;$('sites').value=10;$('fixed').value=12000;$('carta').value='pendiente';$('cotejo').checked=false;render()};
  $('modeltext').textContent='Una regresión estima el aumento del impago a partir de la merma de stock y los días de cierre. Se ajustó en '+n(modelo.nTrain)+' cohortes ficticias y se evaluó en otras '+n(modelo.nTest)+'. Error absoluto medio: '+n(modelo.mae)+' puntos de probabilidad, frente a '+n(modelo.maeBase)+' al usar el promedio. Los pedidos y aportes son supuestos del comité. Un optimizador evalúa todas las combinaciones, con una medida como máximo por mercado y ejecución en paralelo. En la fase presencial se contrastaría con priorizar por saldo o por aviso distrital.';
  $('mapSource').textContent=window.VIGIA_MAP?.attribution||'Cartografía y coordenadas referenciales. Ver los créditos del mapa en el repositorio.';
  render();
})();
