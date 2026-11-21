/* Mapa sin servicios externos. GeoJSON y puntos en longitud/latitud WGS84. */
window.VIGIA_RENDER_MAP = function (mercados, seleccionado, cerca, cliente, escoger, verCliente) {
  const svg=document.getElementById('map');
  const actual=mercados.find(m=>m.id===seleccionado);
  const W=680,H=320, ns='http://www.w3.org/2000/svg';
  const center=cerca?[actual.lon,actual.lat]:[-78.731,-8.467];
  const scale=cerca?108000:1880;
  const project=p=>[W/2+(p[0]-center[0])*Math.cos(center[1]*Math.PI/180)*scale,H/2-(p[1]-center[1])*scale];
  const add=(tag,props,parent=svg)=>{const el=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(props))el.setAttribute(k,v);parent.appendChild(el);return el};
  const label=(x,y,txt,style={})=>{const e=add('text',{x,y,'font-family':'Segoe UI, sans-serif',...style});e.textContent=txt;return e};
  const act=(el,txt,click)=>{el.setAttribute('tabindex',0);el.setAttribute('role','button');el.setAttribute('aria-label',txt);el.setAttribute('class','mapmark');el.addEventListener('click',click);el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();click()}});const title=add('title',{},el);title.textContent=txt};
  svg.replaceChildren();svg.setAttribute('preserveAspectRatio','xMidYMid meet');
  add('rect',{width:W,height:H,fill:'#e7ebdf'});
  const palette={road:['#a98464',2.3],highway:['#a98464',2.3],street:['#faf9f3',1.7],water:['#86b5b2',2],river:['#86b5b2',2],contour:['#d4dacb',.8]};
  const drawLine=(line,color,width,fill='none',closed=false)=>{
    if(!line.length)return;const points=line.map(project);
    if(points.every(p=>p[0]<-12)||points.every(p=>p[0]>W+12)||points.every(p=>p[1]<-12)||points.every(p=>p[1]>H+12))return;
    const d=points.map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ')+(closed?' Z':'');
    add('path',{d,fill,stroke:color,'stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round'});
  };
  const features=window.VIGIA_MAP?.features||[];
  for(const f of features){const g=f.geometry,k=f.properties?.kind; if(!g)continue;
    const [color,width]=palette[k]||['#d2d9cc',1];
    if(g.type==='LineString')drawLine(g.coordinates,color,width);
    if(g.type==='MultiLineString')g.coordinates.forEach(l=>drawLine(l,color,width));
    if(g.type==='Polygon'||g.type==='MultiPolygon'){const polygons=g.type==='Polygon'?[g.coordinates]:g.coordinates;for(const p of polygons)if(p[0])drawLine(p[0],color,.5,k==='water'?'#b1d4d1':k==='field'?'#cddcc6':'#daddce',true)}
  }
  for(const m of cerca?[actual]:mercados){const [x,y]=project([m.lon,m.lat]);
    if(cerca){for(const b of m.clientes){const [bx,by]=project([b.lon,b.lat]);const g=add('g',{});add('circle',{cx:bx,cy:by,r:b.id===cliente?9:7,fill:b.id===cliente?'#133d33':'#317e63',stroke:'#fff','stroke-width':2},g);act(g,'Ver cliente simulado '+b.id,()=>verCliente(b.id))}}
    const g=add('g',{});add('circle',{cx:x,cy:y,r:cerca?7:11,fill:'#c76f3d',stroke:'white','stroke-width':2.5},g);
    act(g,'Explorar '+m.nombre,()=>escoger(m.id,true));
    if(!cerca){const left=m.id==='las';label(x+(left?-16:16),y+(left?13:-3),m.nombre,{'text-anchor':left?'end':'start','font-size':15,'font-weight':700,fill:'#25453a',stroke:'#f7f9ef','stroke-width':4,'paint-order':'stroke'});label(x+(left?-16:16),y+(left?29:13),m.clientes.length+' clientes ficticios',{'text-anchor':left?'end':'start','font-size':11,fill:'#425b4b',stroke:'#f7f9ef','stroke-width':3,'paint-order':'stroke'})}
  }
  const meters=cerca?100:5000;const bar=scale*meters/111320;
  add('path',{d:'M 15 289 v 4 h '+bar.toFixed(1)+' v -4',fill:'none',stroke:'#52685b','stroke-width':1.6});label(15,307,cerca?'100 m':'5 km',{'font-size':10,fill:'#405248'});
};
