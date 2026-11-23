# Vigía para la prevención de pérdidas en mercados

**Cajathón 2026 · RIE-01 · Microfinanzas resilientes al clima**

**Decisión que proponemos a Caja Trujillo.** Cuando llega un aviso de lluvias, ¿conviene pagar una medida antes de que empiece el evento, buscar un aporte o reservar el dinero? Vigía muestra al comité el costo para la Caja, la pérdida que podría evitar en los préstamos y la mercadería que podrían conservar los comerciantes. Deja a la vista qué dato puede cambiar la elección.

## Problema abordado

El agua que entra a un puesto puede arruinar las existencias compradas a crédito. Cuando varios negocios del mismo mercado pierden mercadería o cierran a la vez, se acumula el riesgo para la Caja. Una provincia puede figurar en un aviso aunque dos mercados tengan accesos, costos y medidas de protección distintos. El comité necesita saber dónde todavía puede actuar y qué desembolso se justifica.

## Concepto de solución

Al recibir un aviso, Vigía identifica los mercados que merecen revisión, reúne su cartera agregada y compara medidas que puedan ejecutarse a tiempo. La agencia confirma el lugar, el precio y las condiciones. El comité ve el beneficio esperado frente a esperar, el costo máximo que puede pagar y el motivo de cada descarte. Puede reservar los fondos, pedir una cotización mejor o autorizar una medida mediante el procedimiento de la Caja.

## Impacto esperado

En el ejercicio de Chiclayo hay 15 créditos ficticios y S/ 280 000 de saldo. Dar prioridad al mercado con más saldo lleva a los estantes del Modelo. Cuestan S/ 900 frente a S/ 825 de pérdida crediticia evitada. La revisión completa reserva los fondos. Si un proveedor cubre S/ 1 100 de la barrera de José Balta, una ficha confirma que se puede instalar y quedan 24 horas, la Caja aportaría S/ 300 para evitar S/ 780 de pérdida. El saldo favorable sería S/ 480. Esa medida también preservaría en promedio S/ 2 813 en mercadería, según los supuestos. Un estudio de campo tendría que medir los resultados. [Prueba y cuentas](Prueba_Chiclayo.md)

## Enfoque tecnológico

El prototipo usa una regresión ajustada con ejemplos sintéticos para relacionar la merma y los días de cierre con el riesgo de impago. Las reglas de gasto comprueban costo, aporte, verificación técnica y plazo. La probabilidad local de inundación se introduce como supuesto. Excel reproduce las mismas cuentas. La oportunidad tecnológica es mantener varios expedientes actualizados cuando cambian los avisos, las ofertas y las horas disponibles. La aprobación del gasto corresponde al comité.

## Tecnología preexistente

Presentamos como trabajo previo un simulador de tres mercados, una reconstrucción del aviso 103 de SENAMHI de abril de 2025, dos expedientes precargados de Chiclayo y un Excel editable. La prueba comprueba qué decisión resulta de cuatro combinaciones de documentos y tiempo. El aviso, el mapa y la noticia posterior son reales. Los saldos, la probabilidad local, las cotizaciones, las fichas y los efectos económicos son simulados. [Excel de la prueba](Comparacion_Chiclayo.xlsx) · [Escenarios de campaña](Escenarios_de_campana.md)

## Funcionalidad crítica

En la presencial construiremos la entrada de un aviso y una tabla que el prototipo nunca haya visto. Un revisor verá el documento, su fecha, vigencia, zona y versión junto a los mercados que se pudieron ubicar. Una actualización deberá recalcular la decisión y conservar la versión anterior con su motivo. Cuando falte un dato indispensable, aparecerá una tarea concreta para la agencia. Para cartas de formatos diversos, probaremos un lector asistido por un modelo de lenguaje que devuelva monto, vigencia y cita. Trabajará con documentos ficticios o autorizados y requerirá cotejo humano.

## Nivel de desarrollo esperado

**Primera jornada.** Importar un aviso público y un CSV agregado por mercado, validar sus campos, identificar la precisión geográfica disponible y generar un expediente revisable. Utilizar una segunda versión del aviso para comprobar que actualiza el mismo episodio sin duplicar decisiones. Guardar qué fuente y versión respaldaron cada dato.

**Segunda jornada.** Incorporar una cotización u oferta nueva, probar vencimientos, ficha incompleta y tiempo insuficiente, y exportar el acta con gasto, alternativa descartada y supuestos. Dos integrantes resolverán casos equivalentes en orden alternado con Excel completo y con Vigía. Publicaremos los minutos hasta una decisión revisada, las coincidencias y los gastos improcedentes aceptados, con sus denominadores. La meta de seguridad es cero aprobaciones improcedentes en los casos de control.

## Factibilidad y dependencias

Podemos completar ambas jornadas con fuentes públicas y una tabla sintética, sin entrevistar a comerciantes ni recibir datos personales. A los Owners pediríamos la **unidad geográfica que realmente manejan**, una regla de derivación o aprobación y, si pueden facilitarlo, conteo y saldo por zona con fecha de corte. Si la Caja solo identifica distritos, las sedes quedarían pendientes de cotejo antes de imputarles cartera. Para un piloto real se requieren un responsable autorizado, cotización, inspección segura y capacidad disponible. Comparar después daños de inventario, reapertura y recuperación de créditos entre grupos comparables permitiría revisar el modelo. Las compras nuevas y la inversión externa se medirían mediante pedidos o desembolsos verificables.

## Resumen para un campo único

Vigía ayuda a Caja Trujillo a decidir dónde financiar prevención antes de una lluvia y cuándo conviene reservar el presupuesto. Reprodujimos un aviso real de Chiclayo con 15 créditos simulados. El mercado de mayor saldo tendría un resultado de −S/ 75. Una barrera en otro mercado podría dejar S/ 480 netos si se confirma el aporte privado, la viabilidad técnica y el plazo. Una revisión completa en Excel llega a la misma conclusión. En la presencial construiremos la carga de un aviso y una cartera nuevos, el manejo de versiones y la lectura revisada de ofertas. Mediremos el tiempo y los errores frente a Excel. El impacto real sobre los comerciantes y la cartera requerirá un piloto posterior.

**Demo privada.** [https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1](https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1)

**Referencias.** [Aviso SENAMHI 103](https://www.gob.pe/institucion/senamhi/informes-publicaciones/6709709-aviso-meteorologico-n-103-2025-dz2) · [Reporte del Mercado Modelo](https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048) · [Bases del certamen, sección 3.3](https://cajathon.cajatrujillo.com.pe/bases/)
