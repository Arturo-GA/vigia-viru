# Vigía | Prueba de reservas ante cierres simultáneos

**Primer concepto estudiado para RIE-01 · Microfinanzas resilientes al clima**

El ensayo posterior con servicios reales de encomiendas llevó al mismo resultado que la revisión convencional. El equipo dejó esta versión como antecedente. Para decidir qué plantear el 24, el expediente vigente reúne la prueba con depósitos reales de Caja Trujillo, los dos corredores que ameritan verificación y el dictamen sobre capital de trabajo contingente. [Leer la investigación más reciente](../evidencia/credito-clima/README.md)

## 1. Problema que abordamos

Un mercado puede contratar a dos proveedores y seguir dependiendo del mismo tramo o del mismo almacén. Con lluvias intensas, varias rutas pueden quedar interrumpidas a la vez. Los negocios que se quedan sin un respaldo utilizable pueden perder mercadería, ventas y capital de trabajo. Riesgos necesita distinguir qué contingencia merece evaluarse antes de la temporada y en qué parte de su cartera se concentra la exposición residual.

## 2. Solución y usuario

Antes de comprometer dinero, Riesgos somete las reservas propuestas por agencias, asociaciones o proveedores a los mismos cierres. La prueba identifica qué mercancía queda accesible, si alcanza para los negocios previstos y si dos propuestas reclaman la misma capacidad. Compara las combinaciones dentro del presupuesto e indica qué condición cambiaría la selección. La asociación y sus operadores validan costos, inventario, caducidad y acceso final. La Caja decidiría qué respaldos estudiar o derivar de acuerdo con sus facultades y políticas.

## 3. Impacto esperado y evidencia

El indicador de preparación es el número de **comercios únicos que conservan una alternativa operativa en el peor escenario evaluado**, junto con su costo y los negocios que siguen sin respaldo. La demo permite modificar presupuesto y disponibilidad del almacén para 24 comercios ficticios. En un piloto habría que observar cuántos recibieron la mercadería dentro del plazo y con qué margen después de fletes, merma y costo de la reserva. Para la Caja se medirían por separado sus costos y resultados crediticios en grupos comparables.

El cambio de enfoque surgió de una comparación con partes reales de Piura. Cada edición del COEN documenta cuatro tramos interrumpidos simultáneamente. Con ocho grupos sintéticos de seis mercados por episodio, dos comparadores independientes de IA en rol de analista alcanzaron el mismo óptimo que el sistema. El empate motivó ensayar otra decisión: identificar antes de las lluvias un respaldo contratado que fallaría por compartir la misma vía o reserva. La utilidad frente al proceso actual de la Caja y las pérdidas que podrían evitarse requieren evidencia operativa. [Ensayo reproducible y fuentes](Ensayo_multicorte.md)

## 4. Enfoque tecnológico

La demo relaciona mercado, proveedor, ruta y recurso disponible. Evalúa cierres y capacidad, cuenta negocios distintos y compara planes viables. La selección de la combinación y el cálculo del costo usan reglas auditables. Para documentos heterogéneos, en la presencial proponemos probar un lector asistido por IA que extraiga el tramo de un parte y la reserva física, cantidad, vigencia y restricciones de una oferta. Cada dato tendrá una cita y una procedencia que pueda revisar una persona. La duplicación de un recurso o una vigencia dudosa deberá resolverse antes de contar capacidad.

## 5. Componentes preexistentes

El equipo aporta el ensayo con boletines históricos de 2017 y 2023, el simulador local de decisiones preventivas, sus datos sintéticos, un cálculo independiente de referencia y la interfaz privada en Codespaces. También cuenta con una primera demo de priorización y un lector experimental de frases de tránsito de un solo tramo. Las fuentes públicas conservan sus respectivas autorías. La tipografía Roboto se distribuye con su [licencia](../demo_viru/dist/media/Roboto-LICENSE.txt). El equipo identificará la revisión de partida y documentará las condiciones de cada componente que incorpore.

## 6. Desarrollo nuevo en la presencial

El jurado podrá aportar un parte oficial previamente reservado y dos ofertas ficticias o autorizadas en un formato acordado. Construiremos el ingreso de estos documentos, la extracción de hechos con su cita, la revisión de posibles duplicados del mismo recurso y el registro de cambios. Cuando llegue una oferta corregida, el sistema deberá recalcular la capacidad, retirar compromisos incompatibles y explicar si cambia el plan. Se podrá exportar el resultado con fuentes, condiciones pendientes y autorización requerida.

## 7. Nivel de desarrollo al cierre

El primer día integraremos un formato de documento con una ficha de mercado y una unidad común de capacidad. El segundo mostraremos que una corrección de ruta, vigencia o inventario modifica una decisión. Un lote reservado incluirá una oferta duplicada, otra que llegue demasiado tarde y una válida en un cierre simple cuyo respaldo sea inaccesible con cierres simultáneos. Compararemos con especialistas que dispongan de las mismas fichas y herramientas. Entregaremos el prototipo, historial de versiones, resultados de validación y expediente exportado.

## 8. Factibilidad y dependencias

Desde Lima podemos reproducir cierres publicados y probar el funcionamiento con ofertas y cartera sintéticas. Para pasar a un piloto, Tecnología tendría que confirmar qué agregados por mercado y giro se pueden vincular al ejercicio y quién recibiría la evaluación. Un proveedor o una asociación deberá confirmar de forma verificable la ubicación y capacidad disponibles, el precio completo y los compromisos previos. A la instancia competente de la Caja le corresponde verificar finalidad, elegibilidad y modalidad de una posible inversión. Si faltan esas confirmaciones, la salida es una brecha que investigar. Un despliegue posterior debería demostrar que el valor atribuible supera los costos de alta, reserva, renovación, operación y revisión.

**Demo interactiva privada**

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

**Bases y formulario del equipo**

https://cajathon.cajatrujillo.com.pe/bases/

https://cajathon.cajatrujillo.com.pe/equipos/#concepto
