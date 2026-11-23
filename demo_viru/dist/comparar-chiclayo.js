(function (root) {
  'use strict';

  function centimos(importe) {
    return Math.sign(importe) * Math.round((Math.abs(importe) + 1e-9) * 100) / 100 || 0;
  }

  function comparar(escenario, presupuesto = root.VIGIA_CHICLAYO_CASO.presupuesto) {
    const datos = root.VIGIA_DATA;
    const motor = root.VIGIA_MOTOR;
    const filas = root.VIGIA_CHICLAYO_CASO.acciones.map(accion => {
      const mercado = datos.mercados.find(m => m.id === accion.mercado);
      const medida = mercado.medidas.find(m => m.id === accion.medida);
      const evidencia = escenario.carta ? motor.escenarios.proveedor : motor.escenarios.base;
      const cuenta = motor.evaluar(mercado, medida, mercado.q, datos.modelo, evidencia);
      const costo = centimos(cuenta.costo);
      const bruto = centimos(cuenta.bruto);
      const horas = motor.horas[medida.id];
      const motivos = [];
      if (mercado.id === 'balta' && !escenario.fichaBalta) motivos.push('Falta verificar el acceso y la instalación de la barrera');
      if (horas > escenario.horas) motivos.push('La ejecución excede el plazo disponible');
      if (costo > presupuesto) motivos.push('El aporte de la Caja excede el presupuesto');
      return {
        mercado: mercado.id, medida: medida.id, nombreMercado: mercado.nombre, nombreMedida: medida.nombre,
        clientes: mercado.clientes.length, saldo: mercado.saldo, horas, costoBruto: medida.costo,
        aporte: centimos(cuenta.aporte), costo, bruto, neto: centimos(bruto - costo),
        umbralSaldo: costo / mercado.saldo, stockEvitado: centimos(cuenta.stockSin - cuenta.stockCon),
        viable: motivos.length === 0, motivos
      };
    });
    const viables = filas.filter(fila => fila.viable);
    const simple = [...viables].sort((a, b) => b.saldo - a.saldo)[0] ?? null;
    const completo = viables.filter(fila => fila.neto > 0)
      .sort((a, b) => b.neto - a.neto || a.costo - b.costo)[0] ?? null;
    return {filas, simple, completo};
  }

  root.VIGIA_CHICLAYO = {comparar};
})(globalThis);
