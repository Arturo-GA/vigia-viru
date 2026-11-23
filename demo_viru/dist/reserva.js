"use strict";

function evaluarReserva(aporteAsociacion, capacidad, camion) {
  const precio = 240;
  const tope = 60;
  const puestosConCupo = Math.min(8, Math.floor(capacidad / 3));
  const aportesPuestos = puestosConCupo * 20;
  const pedido = Math.max(0, precio - aportesPuestos - aporteAsociacion);
  const brecha = Math.max(0, pedido - tope);
  const disponible = camion === "disponible";
  const viable = disponible && brecha === 0;
  return {precio, tope, puestosConCupo, aportesPuestos, aporteAsociacion, pedido, brecha,
    puestos: viable ? puestosConCupo : 0, jabas: viable ? puestosConCupo * 3 : 0,
    viable, disponible};
}

if (typeof module !== "undefined") module.exports = {evaluarReserva};

if (typeof document !== "undefined") {
  const byId = id => document.getElementById(id);
  const controles = ["aporte", "cupo", "camion"].map(byId);
  function actualizar() {
    const camion = byId("camion").value;
    const r = evaluarReserva(Number(byId("aporte").value), Number(byId("cupo").value), camion);
    const texto = camion === "salio" ? ["El camión ya salió", "El traslado ya no se puede ejecutar dentro del plazo. Se necesita otra salida confirmada."]
      : camion === "solo" ? ["Falta confirmar la entrega", "El proveedor solo se compromete a cotizar. La asociación necesita una salida y un cupo confirmados."]
      : r.viable ? ["Listo para evaluación", "Los aportes y el respaldo solicitado cubren la oferta. El comité debe autorizarla antes de la salida."]
      : ["Faltan S/" + r.brecha, "El respaldo solicitado supera el tope del ejercicio. La asociación puede confirmar otro aporte antes de la salida."];
    byId("estado").textContent = texto[0];
    byId("explica").textContent = texto[1];
    document.querySelector(".decision").dataset.kind = r.viable ? "ok" : r.disponible ? "wait" : "stop";
    byId("jabas").textContent = r.jabas;
    byId("puestos").textContent = r.puestos;
    const rows = [["Oferta del ejercicio", r.precio], ["Aportes de puestos con espacio", r.aportesPuestos],
      ["Aporte de la asociación", r.aporteAsociacion], ["Respaldo que se pediría", r.pedido], ["Tope de la Caja", r.tope]];
    byId("cuentas").innerHTML = rows.map(([label, value]) => "<div><dt>" + label + "</dt><dd>S/" + value + "</dd></div>").join("");
    byId("detalle").textContent = r.disponible ? "Hay espacio para " + r.puestosConCupo + " puestos. Se necesitan fondos suficientes y autorización para ejecutar la reserva." : "Las cifras son las condiciones de referencia de la oferta. Esta opción carece de traslado confirmado a tiempo.";
    let lineas = "";
    for (let i = 1; i <= 8; i++) {
      const estado = !r.disponible ? "Sin traslado" : i > r.puestosConCupo ? "Sin cupo" : r.viable ? "En plan viable" : "Con cupo, falta aporte";
      lineas += "<tr><th scope='row'>Puesto " + i + "</th><td>3</td><td>" + estado + "</td></tr>";
    }
    byId("lista").innerHTML = "<table><thead><tr><th>Puesto</th><th>Jabas</th><th>Estado simulado</th></tr></thead><tbody>" + lineas + "</tbody></table>";
  }
  function navegar() {
    const id = ["evidencia", "prueba"].includes(location.hash.slice(1)) ? location.hash.slice(1) : "mesa";
    for (const link of document.querySelectorAll(".pestanas a")) {
      const active = link.hash === "#" + id;
      byId(link.hash.slice(1)).hidden = !active;
      if (active) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    }
  }
  controles.forEach(c => c.addEventListener("change", actualizar));
  byId("reiniciar").addEventListener("click", () => { controles.forEach(c => c.selectedIndex = 0); actualizar(); });
  window.addEventListener("hashchange", navegar);
  actualizar();
  navegar();
}
