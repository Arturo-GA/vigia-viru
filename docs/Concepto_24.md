# Vigía Virú · Comité de prevención

**RIE-01 · Microfinanzas resilientes al clima**

[Probar la demo privada](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1) · [Leer la guía ilustrada](Guia_Vigia_Viru.pdf)

**Cuándo presentar.** La meta del equipo es tener el concepto listo el 24 de noviembre. El 21 de noviembre de 2026, la pestaña «Concepto de solución» anunciaba postulación el miércoles 25 y jueves 26. Las bases publicadas conservaban la fecha anterior. El formulario aún estaba cerrado. Los ocho bloques siguientes siguen la sección 3.3 de las bases y se pueden pegar por separado. [Portal del equipo](https://cajathon.cajatrujillo.com.pe/equipos/) · [Bases oficiales](https://cajathon.cajatrujillo.com.pe/bases/)

## Problema abordado

Dos mercados con la misma alerta pueden necesitar inversiones distintas. En uno, mover mercadería a tiempo evita pérdidas de capital y protege el pago de créditos vigentes. En otro, contar con protección confiable podría animar a los comerciantes a reponer más mercadería y a los proveedores a invertir. Antes de gastar, Caja Trujillo necesita saber qué intervención llegaría a tiempo, qué protección adicional aportaría frente a lo que ya existe, quién está dispuesto a financiarla y qué resultados podría verificar después.

## Concepto de solución

Vigía Virú ayuda al comité de Riesgos a asignar presupuesto entre mercados. El comité ubica los negocios en el mapa, fija dinero y plazo, y compara depósito temporal, estantes elevados, barrera desmontable y espera. Para cada opción ve la pérdida crediticia que podría evitar, la mercadería que conservarían los participantes y el costo a cargo de cada parte. Puede ensayar qué cambia si los comerciantes compran más o un proveedor cofinancia la medida. La agencia comprueba cotizaciones, demanda, protección existente y condiciones de ejecución. El comité decide si conviene contratar, negociar o reservar el dinero.

## Impacto esperado

Con S/ 1 200 y 48 horas, una simulación de tres mercados muestra por qué cambia la decisión. Si la Caja solo cuenta pérdidas evitadas, elige un depósito para 20 comerciantes de Virú. El ahorro bancario neto sería S/ 150 y la merma evitada para los comerciantes, S/ 2 250. Si se cumplen dos supuestos adicionales, el comité elegiría estantes en el Modelo de Chiclayo y una barrera en José Balta. Atendería hasta 70 comerciantes simulados con el mismo presupuesto y generaría S/ 1 005 netos esperados para la Caja. Esta segunda decisión depende de S/ 24 000 de compras adicionales en el Modelo y de un proveedor que cubra S/ 1 100 de la barrera en Balta. Ambos efectos comienzan en cero en la demo.

## Enfoque tecnológico

Una regresión entrenada con cohortes sintéticas estima el cambio en la probabilidad de impago a doce meses a partir de la merma de inventario y los días de cierre. El motor combina esa probabilidad con el saldo del crédito y la fracción irrecuperable. Para cada mercado simula el mismo evento con y sin medida. Un optimizador compara combinaciones ejecutables y maximiza pérdida crediticia evitada más margen neto de financiación adicional, menos gasto de la Caja. La eficacia física de cada medida, la probabilidad local del evento, el monto financiado, el tiempo que ese saldo permanece prestado y los aportes son supuestos visibles. El comité puede ensayarlos y elegir esperar.

## Tecnología preexistente

El equipo aporta un simulador web privado con mapa referencial, comparación de escenarios, modelo entrenado y evaluado en datos sintéticos y optimización presupuestal. Los nombres de los mercados y los conteos de puestos tienen respaldo público. Los 30 puntos de clientes, saldos, compras, plazos, precios y aportes son simulados. El censo del INEI identifica los mercados. La evaluación de CENEPRED y el plan municipal de Chiclayo documentan riesgos locales. La alerta de ENFEN aporta contexto regional. La probabilidad semanal usada en el ejercicio es una hipótesis local independiente. El código del simulador ya existe al presentar el concepto.

## Funcionalidad crítica

En la etapa presencial construiremos la importación validada de una tabla agregada por mercado y un ensayo que reconstruya un episodio histórico independiente con la información disponible antes del evento. Compararemos la asignación por alerta distrital, por saldo expuesto y por recomendación del modelo bajo igual presupuesto y plazo. Para cada alternativa contrastaremos costo, tiempo de activación, comerciantes alcanzables y pérdida esperada. Marcaremos los supuestos que cuentan con cotización, pedido o compromiso verificable. Si un municipio o programa público ya cubre la misma intervención, reestimaremos únicamente el efecto adicional de la medida que financiaría la Caja.

## Nivel de desarrollo esperado

En dos días entregaremos una recomendación reproducible y mostraremos qué evidencia cambia el mercado elegido. El primer día verificaremos el episodio histórico, cotizaremos medidas y recogeremos con consentimiento el último pedido de comerciantes voluntarios. El segundo contrastaremos el pedido previsto al mismo precio con y sin un cupo de protección, registraremos los pedidos confirmados y distinguiremos intención de compra de dinero comprometido. Una ficha de seguimiento permitirá verificar entregas a 30 días, renovaciones y saldo financiado. Para medir inversión duradera de terceros, registraremos por separado nuevas compras de equipos, capacidad y obras y comprobaremos su ejecución a 90 días. El cambio real en impago requiere seguimiento de cartera.

## Factibilidad y dependencias

Podemos construir y probar con información pública y cartera sintética. Si Caja Trujillo dispone de ellos, solicitamos por mercado cantidad de créditos, saldo agregado, tasa de impago con su horizonte y una regla de aprobación presupuestal. Para un piloto real se necesitan cotización, plazo, capacidad, consentimiento de comerciantes, autorización del mercado y revisión local de seguridad. El proveedor debe documentar cualquier aporte. La agencia consultará al municipio qué obras están instaladas o comprometidas. El despliegue se ampliaría donde haya participantes y capacidad de ejecución verificables. Cada mercado conservará sus propios costos y escenarios.

## Resumen para un campo único

Vigía Virú ayuda al comité de Riesgos de Caja Trujillo a decidir dónde y cómo invertir antes de una inundación. Una IA estima cómo perder mercadería y cerrar días podría afectar los créditos. Un optimizador compara medidas y considera cuánto pagaría la Caja, cuánto capital conservarían los comerciantes y qué margen dejarían compras adicionales financiadas. Con S/ 1 200 y 48 horas, la prevención por sí sola favorece un depósito en Virú y deja S/ 150 netos esperados a la Caja. Si los comerciantes del Modelo de Chiclayo aumentan sus compras y un proveedor cofinancia una barrera en José Balta, el mismo dinero cubre ambos mercados y deja S/ 1 005 netos. Son escenarios simulados. Validaremos con cotizaciones, pedidos y aportes verificables antes de recomendar una inversión real.

## Cuatro decisiones que puede probar el jurado

El presupuesto de S/ 1 200 y el plazo de 48 horas son iguales en los cuatro escenarios. El ejercicio inicial usa costo fijo de campaña cero. Los efectos comerciales y aportes empiezan en cero y se activan para examinar hipótesis concretas.

| Escenario | Mercado y medida | Qué mueve la decisión | Gasto de la Caja | Beneficio neto esperado de la Caja |
|---|---|---|---:|---:|
| Solo prevención | Luis Alberto Sánchez, Virú · depósito temporal | S/ 1 350 de pérdida crediticia evitada | S/ 1 200 | S/ 150 |
| Más compras | Modelo de Chiclayo · estantes elevados | S/ 825 de pérdida evitada + S/ 600 de margen incremental | S/ 900 | S/ 525 |
| Aporte del proveedor | José Balta, Chiclayo · barrera desmontable | S/ 780 de pérdida evitada. El proveedor cubriría S/ 1 100 de S/ 1 400 | S/ 300 | S/ 480 |
| Ambos efectos | Estantes en el Modelo y barrera en José Balta | S/ 1 605 de pérdida evitada + S/ 600 de margen | S/ 1 200 | **S/ 1 005** |

**La cuenta de Virú.** En el escenario del depósito, 15 clientes tienen S/ 180 000 de saldo expuesto. Se supone probabilidad local del 30 % de inundación en siete días, pérdida del 50 % del saldo impago e impago a doce meses del 4 % sin evento, 14 % con evento sin protección y 9 % con evento y depósito. Así, la pérdida crediticia esperada baja de S/ 6 300 a S/ 4 950. Sumando el costo preventivo resulta S/ 6 150, con un margen de solo S/ 150. El precio de equilibrio es S/ 1 350 y la probabilidad local de equilibrio es aproximadamente 26,67 %. Para los 20 comerciantes, S/ 30 000 de inventario × 30 % de probabilidad × reducción del daño del 50 % al 25 % da S/ 2 250 de mercadería conservada en promedio.

**La cuenta del Modelo.** De S/ 24 000 de compras atribuibles a la protección, se supone que la Caja financiaría el 50 %, con un saldo equivalente a doce meses completos y margen anual neto del 5 %. El cálculo es S/ 24 000 × 50 % × 12/12 × 5 % = S/ 600. Si el saldo equivalente dura tres meses, el margen baja a S/ 150 y, manteniendo lo demás, los estantes dejarían S/ 75 netos. La Caja debería preferir el depósito de Virú de S/ 150 si el aporte en Balta sigue en cero. En campo se comprobarían valor pagado, fuente de fondos y saldo medio con plazo efectivo.

**La cuenta de Balta.** El aporte reduce el desembolso de la Caja de S/ 1 400 a S/ 300. Con S/ 780 de pérdida evitada, la diferencia es S/ 480. El proveedor debe confirmar precio total, aporte, vigencia, condiciones y cómo atendería el pedido. Registrar una sola vez esos S/ 1 100 evita inflar el beneficio al volver a contarlos como ingreso o inversión adicional.

## Alcance y expansión

| Mercado con escenario financiero | Puestos en funcionamiento según INEI, 2016 | Clientes ficticios con crédito | Comerciantes participantes simulados |
|---|---:|---:|---:|
| Luis Alberto Sánchez, Virú | 107 | 15 | 20 |
| Modelo de Chiclayo | 910 | 8 | 40 |
| Mercado de Abastos José Balta, Chiclayo | 524 | 7 | 30 |
| **Total** | **1 541** | **30** | **90** |

Los participantes incluyen a los clientes simulados de cada sede. Si se eligen el Modelo y Balta, las dos medidas sumarían 70 plazas, incluidas las de 15 clientes. Los 1 541 puestos del directorio indican el tamaño histórico y requieren actualización para dimensionar cobertura actual.

**De tres mercados modelados a catorce candidatos.** La lista del equipo reúne once mercados que la Municipalidad de Chiclayo consideró prioritarios y tres de la provincia de Virú identificados en el INEI (Luis Alberto Sánchez, Modelo de Virú y Central de Chao). Diez de los once chiclayanos sumaban 2 699 puestos en funcionamiento en 2016. Los tres de la provincia de Virú sumaban 417. Son 3 116 puestos históricos en trece mercados con conteo identificado. El mercado Del Pueblo (Remigio Silva) queda pendiente de cotejo. En cada sede hay que actualizar el padrón, identificar exposición al agua y cartera elegible, y comprobar qué protección ya existe. Ningún total censal equivale a personas ayudadas.

**Economía de una campaña.** Fuera de la comparación inicial, se puede ensayar un costo fijo de S/ 12 000 para operar diez sedes. Cada sede tendría que dejar en promedio más de S/ 1 200 netos después de su gasto local para cubrir ese monto y dejar beneficio. Con diez sedes hipotéticas idénticas al depósito de Virú, la pérdida crediticia evitada sería S/ 13 500, el gasto local S/ 12 000 y el fijo S/ 12 000. El resultado bancario sería una pérdida neta de S/ 10 500. Al 5 % de margen neto, para cubrirla se necesitarían S/ 210 000 de saldo financiado adicional promedio durante un año. Conservando idénticos el costo fijo y el beneficio local de S/ 150 por sede, a treinta sedes aún faltarían S/ 7 500 y a ochenta se alcanzaría el equilibrio. Verificaremos costos de expansión y saturación antes de usar esa proyección.

**¿La protección atrae inversión?** Una reserva de emergencia permite observar una decisión de compra. Para estudiar una inversión que se repite, acordaríamos con la asociación cuánto durará la protección, capacidad, precio, frecuencia de activación y quién responderá por el inventario. Compararíamos pedidos, inversión en activos y reapertura con la línea de base y con negocios similares aún sin cupo, registrando estacionalidad y cambios de precios. Si hay sobredemanda, puede sortearse el orden de acceso entre voluntarios elegibles en condiciones comparables. Una intención registrada en dos días es indicio de interés. Las facturas pagadas, entregas y activos instalados en el seguimiento permiten cuantificar el cambio. El gasto adicional de un proveedor en equipos se registra aparte del dinero que aporta a la medida y del margen que obtiene la Caja.

## Fuentes verificables

- INEI distingue puestos fijos y puestos en funcionamiento. Las páginas impresas 103 y 107 identifican respectivamente el mercado Luis Alberto Sánchez en Virú y el Modelo y José Balta en Chiclayo. [Directorio de mercados · Virú](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=103) · [Directorio · Chiclayo](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=107)
- La Municipalidad Provincial de Chiclayo publicó una propuesta de plan de contingencia que prioriza once mercados, incluidos el Modelo y José Balta. Esta lista orienta la selección y el cruce de intervenciones con el municipio. [Plan municipal para mercados de Chiclayo](https://www.gob.pe/institucion/munichiclayo/noticias/1413591-para-aprobacion-elaboran-plan-de-contingencia-y-continuidad-operativa-para-proteger-a-los-mercados-ante-la-ocurrencia-de-el-nino-costero)
- CENEPRED documenta peligro de inundación pluvial en California, Puente Virú y Zaraque. ENFEN mantenía la alerta de El Niño Costero el 13 de noviembre de 2026. La seguridad del depósito y de las rutas se comprueba en terreno. [Evaluación de CENEPRED](https://sigrid.cenepred.gob.pe/sigridv3/documento/4101) · [Comunicado ENFEN 20-2026](https://enfen.imarpe.gob.pe/2026/11/13/comunicado-oficial-enfen-n20-2026/)
- PRODUCE anunció S/ 4 millones para medidas en 87 mercados de cinco regiones del norte. Corresponde verificar la obra y su ejecución en cada sede antes de atribuirle beneficios adicionales a la Caja. [Anuncio de PRODUCE](https://pndp.produce.gob.pe/noticias/produce-destina-s-4-millones-para-proteger-87-mercados-de-abastos-del-norte-frente-al-fenomeno-el-nino/)
- El expediente RIE-01 plantea anticipar riesgo y proteger continuidad y cartera. Las bases piden declarar los desarrollos previos y construir funcionalidad sustantiva durante la etapa presencial. [Expediente del equipo](https://cajathon.cajatrujillo.com.pe/equipos/#expedientes) · [Bases del certamen](https://cajathon.cajatrujillo.com.pe/bases/)
