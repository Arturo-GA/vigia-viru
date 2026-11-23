(() => {
  "use strict";
  const caso = globalThis.VIGIA_CHICLAYO_CASO;
  const { comparar } = globalThis.VIGIA_CHICLAYO;
  const soles = new Intl.NumberFormat("es-PE", {maximumFractionDigits: 2});
  const porcentaje = new Intl.NumberFormat("es-PE", {style: "percent", maximumFractionDigits: 2});
  const porId = id => document.getElementById(id);
  const dinero = valor => (valor < 0 ? "−S/ " : "S/ ") + soles.format(Math.abs(valor));
  const descripciones = {
    base: "Abre el caso inicial. Compara cuánto evitaría perder la Caja con lo que tendría que pagar por cada medida.",
    carta: "Un proveedor ofrece pagar parte de la barrera. Revisa si ese aporte basta para recomendar su instalación.",
    verificada: "Además del aporte, el expediente de prueba confirma que la barrera es técnicamente viable. Observa qué mercado pasa a ser prioritario.",
    plazo: "Se mantienen el aporte y la verificación. El comité se reúne una hora después del corte y quedan 23 horas para actuar."
  };

  function nodo(etiqueta, contenido, clase) {
    const elemento = document.createElement(etiqueta);
    if (contenido !== undefined) elemento.textContent = contenido;
    if (clase) elemento.className = clase;
    return elemento;
  }

  function tarjeta(metodo, seleccion, razon, presupuesto) {
    const tarjeta = nodo("article", undefined, "card");
    const titulo = seleccion ? seleccion.nombreMercado : "Reservar el presupuesto";
    tarjeta.append(nodo("p", metodo, "card-label"), nodo("h3", titulo));
    const importe = seleccion
      ? seleccion.nombreMedida + " · La Caja pagaría " + dinero(seleccion.costo) + "."
      : dinero(presupuesto) + " disponibles para una alternativa posterior.";
    tarjeta.append(nodo("p", importe));
    const saldo = seleccion
      ? "Neto esperado para la Caja: " + dinero(seleccion.neto) + "."
      : "Gasto y beneficio incremental en este escenario: S/ 0.";
    tarjeta.append(nodo("p", saldo, "card-result"), nodo("small", razon));
    return tarjeta;
  }

  function celda(principal, detalle, cabecera = false) {
    const celda = nodo(cabecera ? "th" : "td", principal);
    if (cabecera) celda.scope = "row";
    if (detalle) celda.append(nodo("small", detalle));
    return celda;
  }

  function filaMedida(fila, disponibles) {
    const renglon = nodo("tr");
    const aporte = "Precio " + dinero(fila.costoBruto) + " · aporte " + dinero(fila.aporte);
    const umbral = "Equilibrio en " + porcentaje.format(fila.umbralSaldo) + " del saldo simulado.";
    let condicion = fila.motivos.join(". ");
    if (fila.viable && fila.horas === disponibles) condicion = "Llega justo al límite, sin holgura.";
    renglon.append(
      celda(fila.nombreMedida, fila.nombreMercado, true),
      celda(dinero(fila.saldo), fila.clientes + " clientes simulados"),
      celda(dinero(fila.costo), aporte),
      celda(dinero(fila.bruto), "Neto " + dinero(fila.neto) + ". " + umbral),
      celda(dinero(fila.stockEvitado), "Estimación si se aplica la medida"),
      celda(fila.viable ? "Viable en la prueba" : "Fuera de la selección",
        fila.horas + " horas. " + condicion)
    );
    return renglon;
  }

  function mostrarEscenario(escenario) {
    const saldoDisponible = caso.presupuesto;
    const {filas, simple, completo} = comparar(escenario, saldoDisponible);
    porId("scenario-description").textContent = descripciones[escenario.id];
    const revision = new Date(Date.parse(caso.inicio) - escenario.horas * 3600000);
    const horaLocal = new Intl.DateTimeFormat("es-PE", {
      timeZone: "America/Lima", hour: "2-digit", minute: "2-digit", hourCycle: "h23"
    }).format(revision);
    porId("decision-date").textContent = "2 abr 2025 · " + horaLocal + ", Perú";
    porId("decision-budget").textContent = dinero(saldoDisponible) + " · " + escenario.horas + " h";
    const clientes = filas.reduce((total, fila) => total + fila.clientes, 0);
    const saldo = filas.reduce((total, fila) => total + fila.saldo, 0);
    porId("decision-loans").textContent = dinero(saldo) + " · " + clientes + " clientes";
    porId("decisions").replaceChildren(
      tarjeta("Excel · por saldo", simple,
        "Elige la alternativa viable en el mercado con mayor saldo prestado, aunque el beneficio sea inferior al costo.",
        saldoDisponible),
      tarjeta("Excel · revisión completa", completo,
        "La hoja aplica las condiciones de elegibilidad y compara el beneficio neto con la opción de reservar.",
        saldoDisponible),
      tarjeta("Vigía · revisión automática", completo,
        "Aplica los mismos criterios y expone qué restricción o importe determina la selección.",
        saldoDisponible)
    );
    const comparacion = completo
      ? "La revisión completa en Excel y Vigía seleccionan " + completo.nombreMercado + "."
      : "La revisión completa en Excel y Vigía dejan el presupuesto disponible.";
    const diferencia = (completo?.neto ?? 0) - (simple?.neto ?? 0);
    porId("interpretation").textContent = comparacion + " Frente a ordenar por saldo, el beneficio neto esperado cambia en " +
      dinero(diferencia) + ". El tiempo de revisión humana y el efecto real en la cartera quedan por medir.";
    porId("offers-explainer").textContent =
      "Una medida debe caber en el presupuesto y el plazo, además de contar con su verificación física. El dinero evitado es una estimación del escenario.";
    porId("offers").replaceChildren(...filas.map(fila => filaMedida(fila, escenario.horas)));
  }

  function fuente(item) {
    const parrafo = nodo("p");
    const enlace = nodo("a", item.nombre);
    enlace.href = item.url;
    enlace.target = "_blank";
    enlace.rel = "noopener noreferrer";
    parrafo.append(enlace, document.createTextNode(" · " + item.uso));
    return parrafo;
  }

  const columnas = ["Medida y mercado", "Saldo de cartera", "Gasto simulado de la Caja",
    "Pérdida crediticia que se evitaría", "Mercadería que se conservaría", "Disponibilidad"];
  const encabezado = nodo("tr");
  columnas.forEach(titulo => {
    const th = nodo("th", titulo);
    th.scope = "col";
    encabezado.append(th);
  });
  porId("offers-columns").append(encabezado);
  porId("method").append(
    nodo("p", "Cada mercado tiene una alternativa en esta prueba. Ambos métodos de Excel y Vigía comparten cartera, costos, tiempos, estimaciones y comprobaciones. La hoja por saldo prioriza el mayor monto adeudado. La revisión completa y Vigía eligen el mayor beneficio neto positivo entre las alternativas viables, o reservan los fondos."),
    nodo("p", "El gasto de la Caja es el precio de la medida menos el aporte vigente. El beneficio neto es la pérdida crediticia que se evitaría menos ese gasto. Conservar el presupuesto tiene valor incremental cero en el ensayo."),
    nodo("p", "El porcentaje de equilibrio divide el gasto de la Caja por el saldo simulado del mercado. Indica qué parte de ese saldo tendría que evitar perder la Caja para cubrir el gasto de la medida. Los costos adicionales de coordinar reducirían el beneficio."),
    nodo("p", "El aviso 103 se emitió el 1 de abril de 2025 y estuvo vigente desde el 3 de abril a las 00:00 hasta el 4 de abril a las 23:59, hora peruana. Tomamos como plazo operativo las 24 horas desde el momento de la decisión hasta el inicio del aviso. El cuarto escenario reduce esa ventana a 23 horas."),
    nodo("p", "El modelo usa una probabilidad hipotética de inundación local del 25 %. La cartera, los efectos sobre el crédito y la mercadería, las condiciones de las ofertas y sus verificaciones son simulados. El aviso también incluía la provincia de Virú. Esta prueba se concentra en dos mercados de Chiclayo.")
  );
  const select = porId("scenario");
  caso.escenarios.forEach(escenario => select.add(new Option(escenario.nombre, escenario.id)));
  select.addEventListener("change", () => {
    mostrarEscenario(caso.escenarios.find(escenario => escenario.id === select.value));
  });
  porId("sources").replaceChildren(...caso.fuentes.filter(item => !item.posterior).map(fuente));
  porId("outcome-content").append(...caso.fuentes.filter(item => item.posterior).map(fuente),
    nodo("p", "Este reporte se revela después de elegir. Sirve para contrastar el episodio. La pérdida realmente evitada por cada medida sigue pendiente de medición."));
  mostrarEscenario(caso.escenarios[0]);
})();
