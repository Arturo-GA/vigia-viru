(function (root) {
  'use strict';
  function evaluar(m, a, q, modelo) {
    const pdEvento = (merma, dias) => Math.min(1, m.pd + modelo.merma * merma + modelo.dias * dias);
    const perdida = pd => m.saldo * m.lgd * ((1-q)*m.pd + q*pd);
    const sin = perdida(pdEvento(m.merma,m.dias));
    const con = perdida(pdEvento(a.merma,a.dias));
    const bruto = sin-con;
    const ahorroSiOcurre = perdidaCondicional(m,m.merma,m.dias,a,modelo);
    return {sin,con,bruto,total:con+a.costo,neto:bruto-a.costo,costo:a.costo, stockSin:q*m.stock*m.merma,
      stockCon:q*m.stock*a.merma,umbral:ahorroSiOcurre>0?a.costo/ahorroSiOcurre:null,
      pdSin:pdEvento(m.merma,m.dias),pdCon:pdEvento(a.merma,a.dias)};
  }
  function perdidaCondicional(m,merma,dias,a,modelo) {
    const pd = (f,d) => Math.min(1,m.pd+modelo.merma*f+modelo.dias*d);
    return m.saldo*m.lgd*(pd(merma,dias)-pd(a.merma,a.dias));
  }
  function planificar(mercados, qs, presupuesto, modelo) {
    let mejor = {neto:0,costo:0,lista:[]};
    function buscar(i, costo, neto, lista) {
      if(i===mercados.length){
        if(neto>mejor.neto+1e-7 || (Math.abs(neto-mejor.neto)<1e-7 && costo<mejor.costo))
          mejor={neto,costo,lista:[...lista]};
        return;
      }
      buscar(i+1,costo,neto,lista);
      const m=mercados[i];
      for(const a of m.medidas) {
        const e=evaluar(m,a,qs[m.id],modelo);
        if(costo+a.costo<=presupuesto && e.neto>0)
          buscar(i+1,costo+a.costo,neto+e.neto,[...lista,{mercado:m.id,medida:a.id,...e}]);
      }
    }
    buscar(0,0,0,[]);
    return mejor;
  }
  root.VIGIA_MOTOR={evaluar,planificar};
  if(typeof module==='object' && module.exports) module.exports=root.VIGIA_MOTOR;
})(typeof window==='object'?window:globalThis);
