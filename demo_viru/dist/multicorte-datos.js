/* Los estados viales se transcribieron de los boletines enlazados.
 * Todos los pedidos, dependencias, identificadores de comercios y contratos son sintéticos.
 * R1..R4 son identificadores dentro de una edición; cambian de tramo entre episodios.
 */
(function (root, build) {
  const data = build();
  if (typeof module === 'object' && module.exports) module.exports = data;
  else root.VigiaMultiData = data;
})(globalThis, function () {
  'use strict';
  const source17 = {title:'COEN 115 · 7 abril 2017 · página 3', url:'https://www.mindef.gob.pe/informacion/documentos/BOLETIN%20INFORMATIVO%20N115.pdf#page=3'};
  const source23 = {title:'COEN 1328 · 23 abril 2023 · página 21', url:'https://portal.indeci.gob.pe/wp-content/uploads/2023/04/INFORME-DE-EMERGENCIA-N%C2%BA-1328-23ABR2023-LLUVIAS-INTENSAS-EN-EL-DEPARTAMENTO-DE-PIURA-109-DEE-1.pdf#page=21'};
  const followup = {title:'COEN 1380 · control posterior del 26 de abril',url:'https://portal.indeci.gob.pe/wp-content/uploads/2023/04/INFORME-DE-EMERGENCIA-N%C2%BA-1380-26ABR2023-LLUVIAS-INTENSAS-EN-EL-DEPARTAMENTO-DE-PIURA-115-DEE.pdf'};
  const marketSources = [
    {title:'Diagnóstico provincial de Piura · cuadro 60',url:'https://cdn.www.gob.pe/uploads/document/file/6741606/5847910-diagnostico-brechas-infraestructura-o-acceso-servicios-2026-2028.pdf?v=1722903565'},
    {title:'Diagnóstico local · centro de abastos La Unión',url:'https://siar.regionpiura.gob.pe/documentos/siales/sialpiura/repositorio/php0vXZ5M.PDF'},
    {title:'Municipalidad de Sullana · sedes',url:'https://www.gob.pe/institucion/munisullana/sedes'}
  ];
  const markets = [
    'Central de Catacaos', 'Modelo de Piura','Central de Castilla','Modelo de Sullana',
    'Central de Tambogrande','Centro de Abastos La Unión','Central de Castilla','Modelo de Sullana'
  ];
  const routes = [
    ['R1','Acopiador Sierra'],['R1','Depósito Unión → Acopiador Sierra'],
    ['R3','Proveedor del litoral'],['R4','Consorcio Norte'],
    ['R2','Proveedor Valle'],['R3','Proveedor del litoral'],
    ['R4','Consorcio Norte'],['R4','Consorcio Norte']
  ];
  function edition(id,start,counts,minutes,roadRows) {
    const is17 = id==='2017';
    const groups = markets.map((market,i) => {
      const letter = 'ABCDEFGH'[i];
      const count = counts[i];
      const verified = !(is17 ? letter==='G' : letter==='F');
      const dispatched = is17 && letter==='F';
      const handled = is17 ? letter==='H' : letter==='G';
      const impediment = !verified ? 'El origen actual queda por confirmar.' :
        dispatched ? 'El pedido ya salió completo.' :
        handled ? 'El proveedor ya gestionó la modificación con el grupo.' :
        'Pedido modificable. Las partes aceptan el recargo y hay existencias hasta la reposición.';
      return {
        id:letter,market,count, deadline:start+minutes[i], verified,dispatched,handled,
        primary:[routes[i][0]], alternative:letter==='E'?['R1']:[],
        lane:routes[i][1]+' · '+routes[i][0],
        backup:letter==='E' ? 'Segundo proveedor y camión por R1.' : 'Reserva local independiente, con capacidad en el supuesto.',
        note:impediment,
        businesses:Array.from({length:count},(_,n)=>id+'-'+letter+'-'+(n+1))
      };
    });
    return {id,start,groups,title:is17?'7 abril 2017':'23 abril 2023',
      issue:is17?'07/04/2017 · 10:00':'23/04/2023 · 06:50',
      snapshot:is17?'El boletín de las 10:00 presenta estos cuatro tramos como interrumpidos.':'Estado vial a las 00:05; informe emitido a las 06:50 (6 h 45 min después).',
      source:is17?source17:source23,
      roads:roadRows.map(([code,place,note],i)=>({id:'R'+(i+1),code,place,note})),
      blind:['Analista simulado 1','Analista simulado 2'].map(name=>({name,sequence:is17?['D','B','C']:['H','C','D']}))
    };
  }
  const episodes = [
    edition('2017',600,[8,17,13,12,21,16,9,7],[16,31,41,17,45,44,30,39],[
      ['PE-1NT','Paimas – Puente Paraje','Km 26. Se trabajaba en una alternativa.'],
      ['PE-1NK','Catacaos – La Unión','Km 128, Pedregal Chico.'],
      ['PE-04','Óvalo Bayóvar – Bappo','Km 5 y 19 de una misma ruta.'],
      ['PE-1NN','Sullana – El Alamor','Km 52.']
    ]),
    edition('2023',410,[11,12,19,15,24,14,8,16],[31,15,27,45,41,41,40,17],[
      ['PE-1NR','Tambogrande – Chulucanas','Quebrada San Francisco, km 12+900.'],
      ['PE-02C','Sector Morropón','Km 4+832 a 7+197.'],
      ['PE-04','El Cruce – desvío Sechura','La Mina, km 6+000 a 6+100. El parte consigna el desvío por Catacaos, La Unión y Sechura.'],
      ['PE-02A','Desvío Palambla – Cruz Blanca','La Sullanera, km 93. El parte menciona la vía vecinal Los Ranchos.']
    ])
  ];
  const people = (prefix,n) => Array.from({length:n},(_,i)=>prefix+(i+1));
  const valley = people('T',14), city = people('P',10);
  const enrolled = [...valley,...city];
  const allStocks = [...valley.slice(0,8),...city.slice(0,4)];
  const plan = {
    total:enrolled.length,enrolled,budget:1800,capacity:12,
    states:[
      {id:'uno',label:'Un corte en la PE-04',note:'Contrafactual simulado. El desvío está disponible para la carga y el transportista confirma capacidad para 24 comercios.',detour:true},
      {id:'abril17',label:'Cuatro cortes · abril 2017',note:'La PE-04 y Catacaos–La Unión figuran interrumpidas. Ambos proveedores de carretera dependen de ese paso.',detour:false},
      {id:'abril23',label:'Cuatro cortes · abril 2023',note:'El COEN consigna Catacaos–La Unión–Sechura como desvío. Su uso en plazo con capacidad para 24 comercios es un supuesto comercial del ensayo.',detour:true}
    ],
    measures:[
      {id:'camion',name:'Otro transportista',cost:600,kind:'vial',people:enrolled,description:'Ofrece otro camión con el mismo desvío por Catacaos–La Unión. Cuenta solo cuando ese trayecto y la capacidad estén confirmados.'},
      {id:'almacen',name:'Reserva local previa',cost:1200,kind:'almacen',resource:'bodega',people:allStocks,description:'Mercadería apartada antes del evento para 8 comercios de Tambogrande y 4 de Piura. Entrega local supuesta dentro del plazo.'},
      {id:'cupo',name:'Cupo de un mayorista',cost:900,kind:'almacen',resource:'bodega',people:city.slice(0,7),description:'Reserva para 7 comercios de Piura en la misma bodega. Sus cupos son incompatibles con el contrato de reserva local.'},
      {id:'vecinos',name:'Existencias en los puestos',cost:600,kind:'local',people:[...valley.slice(12),...city.slice(6)],description:'Existencias separadas para 2 comercios de Tambogrande y 4 de Piura. Un comercio coincide con el cupo del mayorista.'}
    ]
  };
  return {episodes,marketSources,followup,plan};
});
