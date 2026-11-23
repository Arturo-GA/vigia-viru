# Vigía | Prevención compartida para mercados

**Concepto para el 24 · RIE-01 · Microfinanzas resilientes al clima**

Vigía ayuda a Caja Trujillo a decidir si vale la pena respaldar una medida colectiva para proteger mercadería antes de una lluvia. La asociación del mercado organiza a los puestos, el proveedor confirma qué puede entregar y la Caja evalúa la parte que requiere su apoyo. La primera versión resuelve una decisión en un solo sector de un mercado. País, entidad y campaña del ensayo financiero se documentan en la [comparación histórica](../evidencia/multicampana/README.md).

## Problema y caso de uso

El 1 de abril de 2025 SENAMHI emitió el aviso 103. Los puntos referenciales de los mercados Modelo y José Balta de Chiclayo quedaron en nivel 1 en el cruce diario del equipo. El 3 de abril un reportero de RPP encontró agua en el sector de verduras del Modelo. Un comerciante estimó unos 32 puestos afectados. Antes del agua, una asociación habría necesitado saber qué mercadería mover, qué espacio seguro estaba disponible y a qué hora debía comenzar. El aviso y el reportaje permiten reproducir el contexto. Se desconocen las pérdidas individuales y cuáles de esos puestos eran clientes de Caja Trujillo. [Aviso de SENAMHI](https://www.gob.pe/institucion/senamhi/informes-publicaciones/6709709-aviso-meteorologico-n-103-2025-dz2) · [Cruce de los dos mercados](fuentes/Aviso_103_Chiclayo.md) · [Reporte de RPP desde el mercado](https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048)

Una protección compartida tiene un costo fijo. Un puesto puede querer participar y aun así no poder costear solo el traslado a un lugar seco. La decisión del comité es si respalda la parte pendiente de una reserva **antes de que venza**, con cupos, aportes y condiciones que las partes puedan comprobar. La modalidad de respaldo y las facultades de aprobación deben confirmarse con la Caja. En el prototipo nadie contrae deuda, reserva dinero ni contrata en nombre de terceros.

## Cómo se toma la decisión

1. **Antes de las lluvias**, la asociación propone un espacio seco, accesible y adecuado para el producto. El proveedor indica capacidad en jabas, costo total con traslado, condiciones de cancelación y última hora viable para retirar y dejar la carga a resguardo. La agencia registra con quién debe confirmarse la operación.
2. **Al recibirse el aviso**, cada puesto participante confirma cuántas jabas necesita mover y cuánto aportaría. Vigía cuenta jabas y participantes únicos, comprueba capacidad y calcula el aporte pendiente. Si faltan confirmaciones decisivas, muestra quién puede resolver cada una y hasta cuándo.
3. **El comité ve una ficha** con puestos y unidades con cupo, gasto y aporte solicitado, capacidad restante, hora límite y fuentes. Puede respaldar una cantidad menor, pedir una confirmación o dejar vencer la oferta. El consentimiento de cada participante y una decisión humana preceden a cualquier compromiso real.
4. **Después del traslado**, el operador registra recepción a tiempo, unidades rechazadas, daños y costo real. Un cupo confirmado y una jaba recibida cuentan como resultados distintos. En una prueba de campo habría que observar el valor de la mercadería a la llegada y el desenlace de comercios comparables.

**Ejemplo para explicar la decisión.** Supongamos un traslado con capacidad suficiente que cuesta S/240 en total. Ocho puestos comprometen S/20 cada uno. Quedan S/80 por cubrir. Con un tope de apoyo autorizado de S/60, falta un aporte de S/20. Si la asociación confirma S/20 adicionales a tiempo y se conservan los cupos, la operación pasa a evaluación. Si el almacén pierde capacidad o el camión ya salió, se recalcula cuántas jabas siguen teniendo alternativa. Precio, aportes, tope y participantes son supuestos del ejercicio. El umbral de S/20 mide lo que falta para pagar la oferta. La rentabilidad para el banco requiere evidencia aparte.

**Por qué decidiría la Caja.** La asociación puede organizar y pagar el traslado por su cuenta. La Caja interviene cuando queda un faltante y existe cartera suya potencialmente expuesta. Al completar la ficha, una agencia podría introducir un solo saldo agregado de los participantes clientes, sin compartir nombres. Por ejemplo, ante un costo definitivo de S/60 y S/60.000 de cartera vinculada, la acción tendría que reducir la pérdida esperada de esa cartera en más de S/60 (0,10 % del saldo), además de cubrir el costo operativo, para convenirle financieramente. Son cifras ilustrativas. Si el apoyo es un préstamo recuperable, Riesgos usaría su costo esperado neto. Si se desconocen eficacia, costo o cartera vinculada, el expediente conserva el umbral pendiente de validar. Una decisión de aporte social tendría presupuesto y criterio propios.

## Tecnología y trabajo presencial

La mesa disponible hoy calcula una reserva de Chiclayo a partir de condiciones precargadas. Ocho puestos solicitan tres jabas cada uno. Con S/20 adicionales de la asociación y espacio para 24 jabas, el respaldo requerido baja a S/60. Con cupo para 12, solo cuatro puestos pueden aportar y aún faltan S/80 sobre el tope. La pantalla permite retirar la confirmación del proveedor o indicar que el camión ya salió. El prototipo usa reglas deterministas.

- **Día 1.** Usar el aviso histórico y cargar dos versiones de una oferta. Un lector con modelo de lenguaje extraerá precio, unidad, cupo, condiciones y hora límite con el fragmento que los respalda. Si el texto solo promete cotizar, mostrará «entrega pendiente de confirmar». Un proveedor de Lambayeque, por ejemplo, anuncia que responderá una solicitud en menos de 24 horas. Ese plazo corresponde a la cotización. [Publicación del proveedor](https://palletsstandard.com.pe/cotizacion/)
- **Día 2.** Recibir confirmaciones individuales, guardar versiones con hora y procedencia y contrastar el lector y el proceso completo con un analista que use Excel. El comité revisará casos reservados antes de conocer el desenlace. Participantes y ofertas de prueba estarán identificados como simulados. El equipo podrá operar desde Lima con fichas digitales, un modelo autorizado o un modelo local y documentos públicos. Una plantilla manual permitirá continuar si el lector falla.
- **Responsabilidad de la IA.** Proponer campos con cita y señalar ambigüedades al leer versiones distintas de documentos. Las reglas verifican dinero, cupos, permisos, horas y duplicados. La idoneidad del almacén, su acceso y la entrega exigen confirmación del operador. Si los proveedores trabajan bien con un formulario estructurado, el lector puede resultar prescindible.

## Cómo se gana o pierde la prueba

El mismo aviso, cupos, presupuesto, documentos, actualizaciones y tiempo se entregarán a un analista con una buena plantilla y a otro con Vigía. Alternarán método y casos con versiones diferentes para reducir el aprendizaje de respuestas. Se reservarán casos que ninguna persona haya visto. Una ficha de control preparada por separado indicará qué ofertas vencían, qué aportes existían y qué capacidad podía contarse.

El indicador principal del ejercicio será **jabas asignadas a un traslado viable antes del cierre, al mismo costo**, con el número de puestos únicos atendidos al lado. Se registrarán también el gasto autorizado, los compromisos inviables, el tiempo de revisión y el costo de usar IA. Una decisión con cupo duplicado o entrega sin confirmar cuenta como error aunque sea rápida. Si la plantilla alcanza el mismo resultado y costo, el ejercicio respalda la coordinación colectiva y deja sin justificar la capa de IA.

El piloto físico mediría jabas efectivamente recibidas y margen preservado después de flete, reserva y merma. Para la Caja se compararían recuperación neta y costos frente a una práctica comparable. La primera prueba solo acredita funcionamiento. Ampliar a otro mercado exigiría confirmar un operador, un espacio, comercios interesados y quién puede autorizar el respaldo. Sin un actor que quiera asumir esa función, conservaríamos el resultado como prototipo.

Las bases evalúan impacto potencial (30 %), alineación (25 %), viabilidad técnica (25 %) y factibilidad de construcción (20 %) en la selección virtual. [Bases, secciones 3.3 y 3.4](https://cajathon.cajatrujillo.com.pe/bases/)

**Acceso privado a la mesa interactiva**

https://codespaces.new/Arturo-GA/vigia-viru/tree/reserva-chiclayo?quickstart=1

[Guía de uso en PDF](Guia_Vigia_Viru.pdf) · [Plantilla del mismo ejercicio](Reserva_Chiclayo.xlsx)
