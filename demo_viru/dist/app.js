(() => {
  'use strict';
  const {mercados,modelo}=window.VIGIA_DATA;
  const {evaluar,planificar}=window.VIGIA_MOTOR;
  const $=id=>document.getElementById(id);
  const num=(n,d=0)=>new Intl.NumberFormat('es-PE',{minimumFractionDigits:d,maximumFractionDigits:d}).format(n);
  const sol=(n,d=0)=>(n<-.001?'−':'')+'S/ '+num(Math.abs(n),d);
  const pct=n=>num(n*100,1)+' %';
  const tiempo={almacen:12,estantes:6,barrera:24};
  const texto={almacen:'Trasladar lotes vulnerables antes del cierre a un depósito seguro con custodia y transporte acordados.',estantes:'Elevar mercadería sensible y verificar la capacidad de carga y la altura útil en cada puesto.',barrera:'Instalar una protección desmontable en un acceso apto, con revisión técnica y autorización del administrador.'};
  const altFoto={almacen:'Cajas de mercadería resguardadas en un depósito',estantes:'Mercadería distribuida en estantes elevados',barrera:'Barrera desmontable en el acceso a un mercado'};
  const state={id:'las',medida:'almacen',cerca:false,cliente:null,q:{},presupuesto:1200,horas:48};
  const costosIniciales=mercados.map(m=>m.medidas.map(a=>a.costo));
  const inicialQ=()=>Object.fromEntries(mercados.map(m=>[m.id,m.q]));
  state.q=inicialQ();
  const opt=(id,name)=>{const e=document.createElement('option');e.value=id;e.textContent=name;return e};
  mercados.forEach(m=>$('market').append(opt(m.id,m.nombre)));
  function calcularPlan(){
    const posibles=mercados.map(m=>({...m,medidas:m.medidas.filter(a=>tiempo[a.id]<=state.horas)}));
    return planificar(posibles,state.q,state.presupuesto,modelo);
  }
  function seleccionar(id,acercar=false,medida=null){
    const m=mercados.find(x=>x.id===id);
    const plan=calcularPlan().lista.find(p=>p.mercado===id);
    const orden=[...m.medidas].sort((a,b)=>evaluar(m,b,state.q[id],modelo).neto-evaluar(m,a,state.q[id],modelo).neto);
    state.id=id;state.medida=medida||plan?.medida||orden[0].id;state.cerca=acercar;state.cliente=null;render();
  }
  let vistaDibujada='';
  function mapa(){
    const m=mercados.find(x=>x.id===state.id);
    const vista=[state.id,state.cerca,state.cliente].join('/');
    if(vista===vistaDibujada)return;
    vistaDibujada=vista;
    window.VIGIA_RENDER_MAP(mercados,state.id,state.cerca,state.cliente,seleccionar,id=>{state.cliente=id;mapa()});
    $('zoom').textContent=state.cerca?'Ver corredor':'Acercar mercado';
    const b=m.clientes.find(x=>x.id===state.cliente);
    $('mapinfo').textContent=b?b.id+' · '+b.giro+' · Saldo ficticio '+sol(b.saldo):m.clientes.length+' clientes simulados · '+sol(m.saldo)+' de saldo expuesto. '+(state.cerca?'Elige un punto verde para ver el negocio.':'Acerca un mercado para explorar sus negocios.');
  }
  function render(){
    const plan=calcularPlan(),m=mercados.find(x=>x.id===state.id),a=m.medidas.find(x=>x.id===state.medida),q=state.q[m.id],e=evaluar(m,a,q,modelo);
    const elegido=(mid,aid)=>plan.lista.some(p=>p.mercado===mid&&p.medida===aid);
    const nombres=plan.lista.map(p=>{const mercado=mercados.find(x=>x.id===p.mercado);return '<button class="planlink" data-market="'+p.mercado+'" data-measure="'+p.medida+'">'+mercado.nombre+' · '+mercado.medidas.find(x=>x.id===p.medida).nombre+'</button>'});
    const alcance=plan.lista.reduce((n,p)=>n+mercados.find(x=>x.id===p.mercado).comerciantes,0);
    $('plan').innerHTML='<strong>'+(nombres.length?nombres.join(' / '):'Reservar presupuesto')+'</strong>'+sol(plan.costo)+' asignados · '+sol(plan.neto,2)+' de ahorro neto esperado · '+alcance+' comerciantes en el plan';
    $('market').value=m.id;$('measure').replaceChildren(...m.medidas.map(x=>opt(x.id,x.nombre)));$('measure').value=a.id;
    $('prob').value=Math.round(100*q);$('probOut').textContent=num(100*q)+' %';
    $('recMarket').textContent=m.nombre;$('recName').textContent=a.nombre;$('recCopy').textContent=texto[a.id];$('recCost').textContent=sol(a.costo);$('recTime').textContent=tiempo[a.id]+' horas';
    if(document.activeElement!==$('quote'))$('quote').value=a.costo;
    $('recStatus').textContent=elegido(m.id,a.id)?'Incluida en el plan del comité':tiempo[a.id]>state.horas?'Supera el plazo disponible':a.costo>state.presupuesto?'Supera el presupuesto disponible':'Alternativa fuera del plan recomendado';
    $('photo').src=window.VIGIA_IMAGES?.[a.id]||'media/'+a.id+'.jpg';$('photo').alt=altFoto[a.id];
    const metric=(label,monto,desc,cls='')=>'<div class="metric '+cls+'"><small>'+label+'</small><b>'+sol(monto)+'</b><span>'+desc+'</span></div>';
    $('results').innerHTML='<div class="metrics">'+metric('Caja sin prevención',e.sin,'Pérdida crediticia esperada a 12 meses')+metric('Caja con prevención',e.total,sol(e.con)+' de riesgo + '+sol(a.costo)+' de gasto')+metric(e.neto<0?'Sobrecosto esperado':'Ahorro neto esperado',Math.abs(e.neto),e.neto<0?'La medida aumenta el costo total de la Caja.':'Después de pagar la medida.','gain')+'</div><p class="community"><b>Comerciantes.</b> Pérdida esperada de inventario a costo: '+sol(e.stockSin)+' sin medida y '+sol(e.stockCon)+' con medida. Diferencia: <b>'+sol(e.stockSin-e.stockCon)+'</b> entre '+m.comerciantes+' participantes simulados.</p>';
    $('math').innerHTML='<p>Saldo expuesto '+sol(m.saldo)+' × fracción irrecuperable '+pct(m.lgd)+' × probabilidad media de impago a 12 meses. El escenario pondera una semana sin impacto ('+pct(1-q)+') y una con impacto ('+pct(q)+'). La probabilidad base de impago es '+pct(m.pd)+'. Si ocurre el impacto, el modelo estima '+pct(e.pdSin)+' sin medida y '+pct(e.pdCon)+' con medida.</p><p>Si ocurre el impacto, se supone que el daño al inventario baja de '+pct(m.merma)+' a '+pct(a.merma)+' y el cierre de '+num(m.dias,1)+' a '+num(a.dias,1)+' días. Ahorro bruto esperado para la Caja: '+sol(e.bruto,2)+'. Para cubrir '+sol(a.costo)+' la probabilidad local debe llegar a '+(e.umbral===null?'un umbral indeterminado':pct(e.umbral))+'.</p>'+(m.id==='las'&&a.id==='almacen'?'<p>Desglose del precio inicial de referencia: S/ 500 en viajes agrupados, S/ 400 en depósito y custodia durante siete días y S/ 300 en operación. Falta cotizarlo localmente.</p>':'');
    const rows=[];
    for(const mercado of mercados){
      const sorted=mercado.medidas.map(med=>[med,evaluar(mercado,med,state.q[mercado.id],modelo)]).sort((l,r)=>r[1].neto-l[1].neto);
      for(const [med,val] of sorted){const active=elegido(mercado.id,med.id);rows.push('<tr class="'+(active?'chosen':'')+'"><td><button class="rowbtn" data-market="'+mercado.id+'" data-measure="'+med.id+'">'+med.nombre+'</button><small>'+mercado.nombre+'</small></td><td>'+tiempo[med.id]+' h</td><td>'+sol(med.costo)+'</td><td>'+sol(val.neto,2)+'</td><td>'+(active?'Elegida':tiempo[med.id]>state.horas?'Fuera de plazo':med.costo>state.presupuesto?'Excede fondos':'—')+'</td></tr>')}
    }
    $('alternatives').innerHTML=rows.join('');
    $('modeltext').textContent='Una regresión estima el incremento de la probabilidad de impago a partir del daño al stock y los días de cierre. Se ajustó con '+num(modelo.nTrain)+' cohortes ficticias y se probó en otras '+num(modelo.nTest)+'. Error absoluto medio: '+num(modelo.mae,2)+' puntos porcentuales, frente a '+num(modelo.maeBase,2)+' usando el promedio. Esa prueba verifica el mecanismo en datos simulados. La eficacia de cada medida y la probabilidad de inundación se introducen como supuestos. Un optimizador independiente compara planes bajo presupuesto y plazo, con una medida como máximo por mercado. El comité autoriza después de verificar factibilidad y precio.';
    $('mapSource').textContent=window.VIGIA_MAP?.attribution||'Cartografía referencial del corredor de Virú. Consulta los créditos cartográficos en el repositorio.';
    mapa();
  }
  $('market').onchange=e=>seleccionar(e.target.value,true);
  $('measure').onchange=e=>{state.medida=e.target.value;render()};
  $('zoom').onclick=()=>{state.cerca=!state.cerca;state.cliente=null;mapa()};
  $('budget').oninput=e=>{state.presupuesto=Math.min(50000,Math.max(0,Math.floor(Number(e.target.value)||0)));render()};
  $('budget').onchange=e=>{e.target.value=state.presupuesto};
  $('hours').onchange=e=>{state.horas=Number(e.target.value);render()};
  $('prob').oninput=e=>{state.q[state.id]=Number(e.target.value)/100;render()};
  $('alternatives').onclick=e=>{const b=e.target.closest('[data-measure]');if(b){seleccionar(b.dataset.market,state.cerca,b.dataset.measure);$('detalle').scrollIntoView()}};
  $('plan').onclick=e=>{const b=e.target.closest('[data-measure]');if(b)seleccionar(b.dataset.market,true,b.dataset.measure)};
  $('quote').oninput=e=>{const m=mercados.find(x=>x.id===state.id);m.medidas.find(x=>x.id===state.medida).costo=Math.min(100000,Math.max(0,Math.round(Number(e.target.value)||0)));render()};
  $('quote').onchange=e=>{const m=mercados.find(x=>x.id===state.id);e.target.value=m.medidas.find(x=>x.id===state.medida).costo};
  $('reset').onclick=()=>{mercados.forEach((m,i)=>m.medidas.forEach((a,j)=>{a.costo=costosIniciales[i][j]}));Object.assign(state,{presupuesto:1200,horas:48,q:inicialQ()});$('budget').value=1200;$('hours').value=48;seleccionar('las')};
  render();
})();
