/* Cartografía vectorial local. Las coordenadas y los límites usan longitud, latitud. */
(() => {
  'use strict';

  const NS = 'http://www.w3.org/2000/svg';
  const regiones = [
    {id: 'viru', ciudad: 'Virú', departamento: 'La Libertad'},
    {id: 'chiclayo', ciudad: 'Chiclayo', departamento: 'Lambayeque'},
  ];
  const regionDe = mercado => mercado.id === 'las' ? 'viru' : 'chiclayo';
  const nombreBreve = {las: 'Luis Alberto Sánchez', modelo: 'Modelo', balta: 'José Balta'};
  const fuente = 'system-ui, Segoe UI, sans-serif';
  const capas = ['field', 'town', 'water', 'street', 'road', 'market'];
  const extents = new WeakMap();
  const vistas = new WeakMap();

  function elemento(parent, tag, attrs = {}) {
    const e = document.createElementNS(NS, tag);
    for (const [key, val] of Object.entries(attrs)) e.setAttribute(key, val);
    parent.appendChild(e);
    return e;
  }
  function texto(parent, x, y, contenido, attrs = {}) {
    const t = elemento(parent, 'text', {x, y, 'font-family': fuente, ...attrs});
    t.textContent = contenido;
    return t;
  }
  function boton(g, titulo, clic) {
    g.setAttribute('class', 'mapmark');
    g.setAttribute('role', 'button');
    g.setAttribute('tabindex', '0');
    g.setAttribute('aria-label', titulo);
    elemento(g, 'title').textContent = titulo;
    g.addEventListener('click', clic);
    g.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        clic();
      }
    });
  }

  function limites(coords) {
    let west = Infinity, east = -Infinity, south = Infinity, north = -Infinity;
    for (const [x, y] of coords) {
      west = Math.min(west, x); east = Math.max(east, x);
      south = Math.min(south, y); north = Math.max(north, y);
    }
    return [west, south, east, north];
  }
  function visor(coords, w, h, minAncho, minAlto) {
    const [west, south, east, north] = limites(coords);
    const lon = (east + west) / 2, lat = (north + south) / 2;
    const coseno = Math.cos(lat * Math.PI / 180);
    const escala = Math.min(w / (Math.max(minAncho, east - west) * coseno),
                            h / Math.max(minAlto, north - south));
    return {
      escala,
      limites: [lon - w / (2 * escala * coseno), lat - h / (2 * escala),
                lon + w / (2 * escala * coseno), lat + h / (2 * escala)],
      xy: ([x, y]) => [w / 2 + (x - lon) * escala * coseno, h / 2 - (y - lat) * escala],
    };
  }
  function estilo(tipo, clase, polygon, cerca) {
    if (tipo === 'market') return ['#b47043', '#edc49a', 1.3];
    if (tipo === 'field') return ['none', '#d2dec7', 0];
    if (tipo === 'town') return ['none', '#e3dfd5', 0];
    if (tipo === 'water') return ['#7caaa9', polygon ? '#b5d5d2' : 'none', clase === 'river' ? 2.6 : 1.1];
    if (tipo === 'road') return ['#b59b76', 'none', cerca ? 2.5 : 1.9];
    return ['#fffdf7', 'none', cerca ? 1.9 : 1.35];
  }
  function fondo(parent, region, vista, cerca) {
    const layers = new Map(capas.map(tipo => [tipo, elemento(parent, 'g', {'aria-hidden':true})]));
    const [west, south, east, north] = vista.limites;
    for (const f of window.VIGIA_MAP.features) {
      if (f.properties.region !== region || !layers.has(f.properties.kind)) continue;
      const poly = f.geometry.type === 'Polygon';
      const partes = poly ? f.geometry.coordinates : [f.geometry.coordinates];
      if (!extents.has(f)) extents.set(f, limites(partes[0]));
      const [x0, y0, x1, y1] = extents.get(f);
      if (x0 > east || x1 < west || y0 > north || y1 < south) continue;
      const d = partes.map(linea => linea.map((p, i) => {
        const [x, y] = vista.xy(p);
        return (i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1);
      }).join(' ') + (poly ? ' Z' : '')).join(' ');
      const [stroke, fill, ancho] = estilo(f.properties.kind, f.properties.class, poly, cerca);
      elemento(layers.get(f.properties.kind), 'path', {
        d, fill, stroke, 'stroke-width': ancho, 'fill-rule':'evenodd', 'stroke-linejoin':'round',
      });
    }
  }
  function escalaGrafica(parent, vista, h) {
    const metros = [10, 20, 50, 100, 200, 500, 1000].filter(n => n / 111320 * vista.escala < 66).pop() || 10;
    const largo = metros / 111320 * vista.escala, x = 10, y = h - 7;
    elemento(parent, 'rect', {x:5, y:y-16, width:Math.max(43, largo+11), height:20, rx:3, fill:'#fbfcf5', opacity:0.9});
    texto(parent,x,y-5,metros < 1000 ? metros+' m' : '1 km', {'font-size':9, fill:'#42564c'});
    elemento(parent,'path',{d:'M'+x+' '+(y-3)+'v3h'+largo.toFixed(1)+'v-3', fill:'none',stroke:'#43584c','stroke-width':1.3});
  }
  function marcaMercado(parent, mercado, punto, actual, info, abrir) {
    const [x, y] = punto;
    const g = elemento(parent, 'g', {transform:'translate('+x+' '+y+')', 'data-market':mercado.id});
    elemento(g,'circle',{r:13, fill:'transparent'});
    if (actual) elemento(g,'circle',{r:10, fill:'#fce9cf', stroke:'#884723','stroke-width':1});
    elemento(g,'circle',{r:6, fill:'#b75b2b', stroke:'#fff8ed','stroke-width':1.8});
    if (info) {
      const labelY = mercado.id === 'balta' ? -25 : 22;
      const attrs = {'text-anchor':'middle', 'font-weight':700, fill:'#243d32', stroke:'#fbfbf3',
                     'stroke-width':3.7, 'paint-order':'stroke', 'stroke-linejoin':'round'};
      texto(g,0,labelY,nombreBreve[mercado.id] || mercado.nombre,{...attrs,'font-size':13});
      texto(g,0,labelY+13,mercado.clientes.length+' clientes simulados',{...attrs,'font-size':10,'font-weight':500});
    }
    boton(g,'Acercar '+mercado.nombre+'; '+mercado.clientes.length+' clientes simulados', () => abrir(mercado.id,true));
  }
  function marcaCliente(parent, negocio, vista, elegido, seleccionar) {
    const [cx,cy] = vista.xy([negocio.lon, negocio.lat]);
    const g=elemento(parent,'g',{'data-client':negocio.id});
    elemento(g,'circle',{cx,cy,r:12,fill:'transparent'});
    if(elegido) elemento(g,'circle',{cx,cy,r:10.5,fill:'#e3f5da',stroke:'#224f3d','stroke-width':1.4});
    elemento(g,'circle',{cx,cy,r:elegido?6.5:5.8,fill:elegido?'#153d30':'#387b5f',stroke:'#ffffff','stroke-width':1.7});
    boton(g,negocio.id+' · '+negocio.giro+' · cliente simulado',()=>seleccionar(negocio.id));
  }

  function panel(svg, caja, region, mercados, estado, cerca) {
    const [x, y, w, h] = caja;
    const cabecera = 30, alturaMapa = h - cabecera;
    const g = elemento(svg,'g',{transform:'translate('+x+' '+y+')','data-region':region.id});
    elemento(g,'rect',{width:w,height:h,fill:'#f6f6ec'});
    texto(g,36,20,region.ciudad,{'font-size':14,'font-weight':700,fill:'#294438'});
    texto(g,region.id==='viru'?73:100,20,region.departamento,{'font-size':11,fill:'#526758'});
    const lienzo = elemento(g,'svg',{y:cabecera,width:w,height:alturaMapa,viewBox:'0 0 '+w+' '+alturaMapa,overflow:'hidden'});
    elemento(lienzo,'rect',{width:w,height:alturaMapa,fill:'#e8ece0'});
    const actual = mercados.find(m => m.id === estado.id) || mercados[0];
    const coords = cerca ? [[actual.lon,actual.lat],...actual.clientes.map(b=>[b.lon,b.lat])] : mercados.map(m=>[m.lon,m.lat]);
    const limitesPuntos = limites(coords);
    const margenX = cerca ? (limitesPuntos[2]-limitesPuntos[0]) * 1.8 : (region.id==='viru' ? .010 : .014);
    const margenY = cerca ? (limitesPuntos[3]-limitesPuntos[1]) * 1.65 : .0075;
    const vista = visor(coords, w, alturaMapa, Math.max(margenX,.0016), Math.max(margenY,.00155));
    fondo(lienzo, region.id, vista, cerca);
    escalaGrafica(lienzo, vista, alturaMapa);
    for(const m of mercados) marcaMercado(lienzo,m,vista.xy([m.lon,m.lat]),m.id===estado.id,!cerca,estado.escoger);
    if(cerca) {
      const orden = actual.clientes.slice().sort((a,b) => Number(a.id===estado.cliente)-Number(b.id===estado.cliente));
      for(const negocio of orden) marcaCliente(lienzo,negocio,vista,negocio.id===estado.cliente,estado.verCliente);
    }
    elemento(g,'rect',{x:0.5,y:0.5,width:w-1,height:h-1,fill:'none',stroke:'#c8d0c1','pointer-events':'none'});
  }

  function dibujar(svg, estado) {
    const width = Math.max(250, Math.round(svg.getBoundingClientRect().width || 640));
    const vertical = width < 495 && !estado.cerca;
    const height = estado.cerca ? 268 : vertical ? 342 : 245;
    const foco = svg.contains(document.activeElement) ? document.activeElement.dataset : null;
    svg.setAttribute('viewBox', '0 0 '+width+' '+height);
    svg.style.height = height+'px';
    svg.replaceChildren();
    const actual = estado.mercados.find(m => m.id === estado.id);
    if (!actual) return;
    const regionesActivas = estado.cerca ? regiones.filter(r => r.id===regionDe(actual)) : regiones;
    regionesActivas.forEach((region, i) => {
      const mercados = estado.cerca ? [actual] : estado.mercados.filter(m=>regionDe(m)===region.id);
      if (!mercados.length) return;
      let caja = [0, 0, width, height];
      if (!estado.cerca) {
        const gap=5, w = vertical ? width : (width-gap)/2, h = vertical ? (height-gap)/2 : height;
        caja=[vertical?0:i*(w+gap), vertical?i*(h+gap):0, w, h];
      }
      panel(svg,caja,region,mercados,estado,estado.cerca);
    });
    // Se conserva el foco si un cambio del tamaño reemplazó un marcador.
    if (foco?.client || foco?.market) {
      const tipo = foco.client ? 'client' : 'market';
      [...svg.querySelectorAll('[data-'+tipo+']')].find(el=>el.dataset[tipo]===foco[tipo])?.focus();
    }
    estado.width = width;
  }

  window.VIGIA_RENDER_MAP = function (mercados, seleccionado, cerca, cliente, escoger, verCliente) {
    const svg = document.getElementById('map');
    if (!vistas.has(svg) && window.ResizeObserver) {
      const observer = new ResizeObserver(() => {
        const estado = vistas.get(svg);
        if (estado && Math.round(svg.getBoundingClientRect().width) !== estado.width) dibujar(svg,estado);
      });
      observer.observe(svg);
    }
    const estado = {mercados,id:seleccionado,cerca,cliente,escoger,verCliente};
    vistas.set(svg,estado);
    dibujar(svg,estado);
  };
})();
