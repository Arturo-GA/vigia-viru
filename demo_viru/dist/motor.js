(function (root) {
  'use strict';
  const escenarios = {
    base: {nombre:'Solo prevención', compras:false, proveedor:false},
    compras: {nombre:'Más compras', compras:true, proveedor:false},
    proveedor: {nombre:'Aporte del proveedor', compras:false, proveedor:true},
    ambos: {nombre:'Ambos efectos', compras:true, proveedor:true}
  };
  const horas = {almacen:12, estantes:6, barrera:24};

  function evaluar(m, a, q, modelo, escenario=escenarios.base) {
    const pdEvento = (merma, dias) => Math.min(1, m.pd + modelo.merma * merma + modelo.dias * dias);
    const pdSin = pdEvento(m.merma, m.dias), pdCon = pdEvento(a.merma, a.dias);
    const perdida = pd => m.saldo * m.lgd * ((1-q)*m.pd + q*pd);
    const sin = perdida(pdSin), con = perdida(pdCon), bruto = sin-con;
    const aporte = escenario.proveedor ? Math.min(a.costo, a.aporte) : 0;
    const inversion = escenario.proveedor ? a.inversion : 0;
    const compras = escenario.compras ? a.compras : 0;
    const saldoNuevo = compras * a.financiado/100 * a.meses/12;
    const margen = saldoNuevo * a.margen/100;
    const costo = a.costo - aporte;
    const ahorroSiOcurre = m.saldo*m.lgd*(pdSin-pdCon);
    const total = con + costo;
    return {sin,con,bruto,pdSin,pdCon,total,costo,neto:bruto+margen-costo,
      saldoNuevo,margen,aporte,compras,inversion,stockSin:q*m.stock*m.merma,stockCon:q*m.stock*a.merma,
      umbral:ahorroSiOcurre>0?Math.max(0,(costo-margen)/ahorroSiOcurre):null};
  }

  function planificar(mercados, qs, presupuesto, modelo, escenario=escenarios.base, plazo=48) {
    let mejor = {neto:0,costo:0,lista:[]};
    function buscar(i,costo,neto,lista) {
      if (i===mercados.length) {
        if (neto>mejor.neto+1e-7 || (Math.abs(neto-mejor.neto)<1e-7 && costo<mejor.costo))
          mejor={neto,costo,lista:[...lista]};
        return;
      }
      buscar(i+1,costo,neto,lista);
      const m=mercados[i];
      for (const a of m.medidas) {
        if (horas[a.id]>plazo) continue;
        const e=evaluar(m,a,qs[m.id],modelo,escenario);
        if (costo+e.costo<=presupuesto && e.neto>1e-7)
          buscar(i+1,costo+e.costo,neto+e.neto,[...lista,{mercado:m.id,medida:a.id,...e}]);
      }
    }
    buscar(0,0,0,[]);
    return mejor;
  }
  root.VIGIA_MOTOR={escenarios,horas,evaluar,planificar};
  if(typeof module==='object' && module.exports)module.exports=root.VIGIA_MOTOR;
})(typeof window==='object'?window:globalThis);
