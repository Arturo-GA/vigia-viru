# Vigía Virú · Comité de prevención

**RIE-01 · Microfinanzas resilientes al clima**

**Abrir la demo privada** · [https://codespaces.new/Arturo-GA/vigia-viru/tree/prevencion-mercados?quickstart=1](https://codespaces.new/Arturo-GA/vigia-viru/tree/prevencion-mercados?quickstart=1)

**Guía ilustrada en PDF** · [https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf](https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf)

**Para el equipo.** Preparar el texto para el 24 de noviembre. Al consultar el portal el 21 de noviembre de 2026, la postulación figuraba para el miércoles 25 y jueves 26. Las bases conservaban el calendario anterior. El formulario estaba cerrado. Se pueden copiar los ocho bloques siguientes por separado, según la sección 3.3 de las bases. [Portal del equipo](https://cajathon.cajatrujillo.com.pe/equipos/) · [Bases oficiales](https://cajathon.cajatrujillo.com.pe/bases/)

## Problema abordado

Imaginemos una comerciante que compra parte de su mercadería con un préstamo de Caja Trujillo. Vende la mercadería, repone lo vendido y paga sus cuotas. Si una inundación moja los sacos de arroz que guarda en el suelo, pierde lo que invirtió. Aunque consiga reabrir su puesto, puede faltarle dinero tanto para reponer los sacos como para pagar el préstamo. Si eso les ocurre a muchos puestos a la vez, la Caja también puede perder dinero. Una alerta anuncia lluvias. El comité de Riesgos aún debe decidir en qué mercado actuar, cómo proteger los bienes a tiempo y cuánto vale la pena gastar.

## Concepto de solución

Vigía Virú permite al comité comparar qué pasaría con el mismo mercado si actúa hoy y si espera. Puede pagar el traslado de mercadería a un almacén seguro, elevarla en estantes o instalar una barrera donde se pueda contener el agua. Fija el presupuesto y el plazo. La pantalla le muestra cuánto pondría cada parte, cuánta mercadería se salvaría y cuánto dinero prestado espera recuperar con cada opción. La asociación identifica los lotes y los puestos interesados. La agencia verifica que la medida llegue a tiempo y que la municipalidad no la haya cubierto ya. Con el precio y el alcance confirmados, el comité puede autorizar el gasto o guardar el presupuesto.

## Impacto esperado

Con S/ 1 200 y 48 horas, la simulación elige un almacén para 20 comerciantes de Virú si el único beneficio bancario es recuperar más de los créditos ya otorgados. La Caja evitaría S/ 1 350 en pérdidas y pagaría S/ 1 200. Le quedarían S/ 150 de ahorro, y los comerciantes conservarían S/ 2 250 en mercadería. La elección cambia si, gracias a la protección, los comerciantes del Modelo de Chiclayo hacen S/ 24 000 de compras adicionales financiadas en parte por la Caja y un proveedor cubre S/ 1 100 de una barrera en José Balta. Los estantes y la barrera juntos alcanzarían a 70 comerciantes y dejarían S/ 1 005 netos esperados a la Caja. Estas cifras son simuladas. La demo arranca con las compras adicionales y el aporte del proveedor en cero.

## Enfoque tecnológico

La IA aprende de grupos de negocios ficticios una relación entre dos hechos que se pueden medir —mercadería perdida y días sin vender— y el riesgo de que un préstamo quede impago en los siguientes doce meses. Es un modelo estadístico llamado regresión. Con el saldo pendiente y la parte que la Caja podría recuperar si alguien dejara de pagar, estimamos la pérdida probable en soles. Luego un cálculo distinto prueba combinaciones de mercados y medidas dentro del dinero y tiempo disponibles. Compara la pérdida evitada y la ganancia que dejarían los préstamos nuevos después de costos, y descuenta lo que pagaría la Caja por prevenir. El comité puede cambiar la probabilidad de inundación local, el plazo financiado y los aportes para ver si la elección se sostiene.

**Automatización del piloto.** Cada nueva versión de un aviso oficial abriría o actualizaría un expediente por episodio y mercado. Guardaríamos la zona, la fecha de emisión y de recepción, la vigencia y la fuente. Una revisión del mismo aviso reemplazaría la anterior. Si demora la fuente o faltan datos, la agencia vería qué debe confirmar antes de decidir. El sistema recalcularía solo las sedes afectadas. Para varias regiones probaríamos si resumir lluvia satelital por cuenca añade tiempo útil al aviso oficial.

## Tecnología preexistente

Ya desarrollamos un simulador privado con un mapa, un modelo entrenado y probado con datos ficticios y una comparación automática de planes. Los mercados existen. El INEI contó sus puestos, CENEPRED documentó el peligro de inundación en Puente Virú y Chiclayo publicó su plan para mercados. ENFEN informa sobre El Niño Costero a escala regional. En la demo los 30 puntos de clientes, saldos, compras, plazos, precios y aportes son inventados para ensayar decisiones. También elegimos una probabilidad de inundación local para probar qué sucede con un mercado concreto durante siete días.

## Funcionalidad crítica

La demo ya permite examinar tres cartas ficticias de un proveedor de José Balta. La regla admite el monto cuando el documento está firmado, sigue vigente y la persona que lo revisa coteja la cita. En el piloto probaríamos **un agente documental de solo lectura** para preparar esa ficha a partir de cartas y cotizaciones de formatos distintos. Un modelo de lenguaje (LLM) propondría mercado, monto, vigencia y condiciones, con su fragmento de respaldo. Un dato ausente o contradictorio quedaría pendiente. La agencia verifica la fuente y el comité autoriza el gasto. El motor financiero calcula cada importe con las reglas visibles de la demo.

En la etapa presencial construiremos una función para cargar y revisar una tabla con totales por mercado. Reconstruiremos un episodio histórico usando solo la información disponible antes de la lluvia. Con el mismo presupuesto y plazo, compararemos tres formas de asignar el dinero. La primera sigue la alerta del distrito. La segunda elige donde los negocios deben más dinero a la Caja. La tercera usa el modelo para comparar medidas y sus costos. Mediremos cuántos comerciantes podría alcanzar cada plan, a qué costo y cuánto dinero prestado podría perder la Caja. Una cotización, un pedido o un compromiso firmado permitirán reemplazar supuestos. Si ya hay protección pública, contaremos solo la mejora que agregaría la Caja.

## Nivel de desarrollo esperado

El primer día reconstruiremos el episodio y pediremos cotizaciones y ejemplos voluntarios del último pedido de comerciantes. El segundo día presentaremos una oferta concreta de protección y preguntaremos cuánto pedirían al mismo precio con y sin ella. Registraremos por separado lo que dicen que comprarían, el pedido confirmado por el proveedor y lo que efectivamente paguen. En 48 horas podremos probar si el sistema elige una medida viable y si hay interés en usarla. A 30 días verificaríamos entregas, renovaciones y cuánto se financió. A 90 días comprobaríamos inversiones de terceros, por ejemplo una cámara de frío instalada por un proveedor. El efecto sobre el pago de los créditos requiere observar los meses siguientes.

## Factibilidad y dependencias

El prototipo funciona con datos públicos y préstamos simulados. Si la Caja los tiene disponibles, podemos usar tres datos por mercado. Solicitaríamos el número de créditos, el monto total pendiente de pago y el porcentaje histórico de créditos impagos junto con el periodo en que se midió. También necesitamos saber quién puede aprobar este gasto. Antes de un piloto real, la agencia confirmará cuántos comerciantes participarían, qué capacidad ofrece el proveedor, precio, plazo y aporte. Verificará con el mercado y el municipio la seguridad del lugar, los permisos y las obras instaladas o comprometidas. Para ampliar el piloto se repetiría esa comprobación en cada sede.

## Resumen para un campo único

Cuando una inundación arruina la mercadería, el comerciante pierde lo que pagó por ella y puede quedarse sin dinero para reponerla o devolver su préstamo. Vigía Virú ayuda a Caja Trujillo a decidir qué prevención merece financiar. Una IA estima el riesgo de impago según la mercadería perdida y los días de cierre. El sistema compara lo que cada medida cuesta con el dinero que la Caja podría recuperar o ganar por financiar nuevas compras. Con S/ 1 200 y 48 horas, un depósito en Virú dejaría S/ 150 de ahorro neto. Si los comerciantes del Modelo compran más y un proveedor ayuda a pagar una barrera en José Balta, se podrían proteger ambos mercados y obtener S/ 1 005 netos. Son cifras simuladas. La demo recalcula si vence o se confirma un aporte. En campo probaríamos un agente lector de cotizaciones con respaldo textual y revisión humana.

## Cuatro decisiones que puede probar el jurado

En cada fila el comité tiene S/ 1 200 y 48 horas para actuar. «Gasto de la Caja» es lo que sale de su presupuesto. «Beneficio neto esperado» es la mejora para la Caja frente a esperar, después de pagar la medida. La mercadería que salvan los puestos se mide por separado. La comparación inicial supone que montar la campaña no añade un gasto fijo. Compras y aportes empiezan en cero. Actívalos de uno en uno para ver qué hace cambiar la elección.

| Escenario | Mercado y medida | Qué mueve la decisión | Gasto de la Caja | Beneficio neto esperado de la Caja |
|---|---|---|---:|---:|
| Solo prevención | Luis Alberto Sánchez, Virú · depósito temporal | S/ 1 350 de pérdida crediticia evitada | S/ 1 200 | S/ 150 |
| Más compras | Modelo de Chiclayo · estantes elevados | S/ 825 de pérdida evitada + S/ 600 de margen incremental | S/ 900 | S/ 525 |
| Aporte del proveedor | José Balta, Chiclayo · barrera desmontable | S/ 780 de pérdida evitada. El proveedor cubriría S/ 1 100 de S/ 1 400 | S/ 300 | S/ 480 |
| Ambos efectos | Estantes en el Modelo y barrera en José Balta | S/ 1 605 de pérdida evitada + S/ 600 de margen | S/ 1 200 | **S/ 1 005** |

**Virú · ¿Por qué gastar dinero antes de que llueva?** Los 15 clientes del ejemplo deben en conjunto S/ 180 000. El ejercicio supone un 30 % de probabilidad de inundación local en siete días. A doce meses, el riesgo de impago sería 4 % sin inundación, 14 % con inundación sin depósito y 9 % con inundación y depósito. Si hay impago, la Caja recuperaría la mitad del saldo pendiente. Al ponderar los escenarios, la pérdida esperada es S/ 6 300 sin prevención y S/ 4 950 con depósito. Al sumar los S/ 1 200 que cuesta proteger, el total sería S/ 6 150. Frente a esperar, la Caja ganaría S/ 150 en promedio. El ahorro desaparece si el depósito cuesta S/ 1 350 o si la probabilidad local baja a aproximadamente 26,67 %, dejando lo demás igual. Para los comerciantes, la mercadería en juego vale S/ 30 000. Si se inunda, el daño bajaría de 50 % a 25 %. Al ponderarlo por el 30 % de probabilidad, conservarían S/ 2 250 en promedio.

**Modelo de Chiclayo · ¿De dónde sale la ganancia por prestar más?** Supongamos que los estantes animan a hacer S/ 24 000 en compras que no se harían sin protección. Si la Caja financia la mitad, prestaría S/ 12 000. Es el dinero que los comerciantes deben devolver. La ganancia de la Caja es lo que le queda de los intereses después de pagar sus propios fondos, administrar el préstamo y cubrir las pérdidas previstas. Si conserva en promedio esos S/ 12 000 prestados todo un año con margen neto de 5 %, gana S/ 600. Los S/ 825 que evita perder en créditos vigentes, más S/ 600 de ganancia nueva, menos S/ 900 por los estantes dan S/ 525. Si el dinero permanece prestado solo tres meses, la ganancia nueva baja a S/ 150 y el resultado a S/ 75. En ese caso el depósito de Virú vuelve a ser preferible si el aporte en Balta sigue en cero. Comprobaríamos la compra efectivamente pagada, quién la financió y durante cuánto tiempo.

**José Balta · ¿Por qué un proveedor cambia la elección?** Una barrera cuesta S/ 1 400 y evitaría S/ 780 en pérdidas de la Caja. Un proveedor al que le conviene seguir entregando al mercado podría cubrir S/ 1 100 de la instalación. Eso dejaría S/ 300 por pagar a la Caja. Su beneficio sería S/ 780 menos S/ 300, es decir, S/ 480. Habría que pedirle al proveedor una confirmación escrita con monto, vigencia y condiciones. El aporte se registra una sola vez, como parte de la factura que el proveedor acepta cubrir.

## Alcance y expansión

| Mercado con escenario financiero | Puestos en funcionamiento según INEI, 2016 | Clientes ficticios con crédito | Comerciantes participantes simulados |
|---|---:|---:|---:|
| Luis Alberto Sánchez, Virú | 107 | 15 | 20 |
| Modelo de Chiclayo | 910 | 8 | 40 |
| Mercado de Abastos José Balta, Chiclayo | 524 | 7 | 30 |
| **Total** | **1 541** | **30** | **90** |

Los participantes incluyen a los clientes simulados de cada sede. Si se eligen el Modelo y Balta, las dos medidas sumarían 70 plazas, incluidas las de 15 clientes. Los 1 541 puestos del directorio indican el tamaño histórico y requieren actualización para dimensionar cobertura actual.

**De tres mercados modelados a catorce candidatos.** La lista del equipo reúne once mercados que la Municipalidad de Chiclayo consideró prioritarios y tres de la provincia de Virú identificados en el INEI (Luis Alberto Sánchez, Modelo de Virú y Central de Chao). Diez de los once chiclayanos sumaban 2 699 puestos en funcionamiento en 2016. Los tres de la provincia de Virú sumaban 417. Son 3 116 puestos históricos en trece mercados con conteo identificado. El mercado Del Pueblo (Remigio Silva) queda pendiente de cotejo. En cada sede hay que actualizar el padrón, identificar exposición al agua y negocios con crédito, y comprobar qué protección ya existe. Ningún total censal equivale a personas ayudadas.

**Economía de una campaña.** Fuera de la comparación inicial, se puede ensayar un costo fijo de S/ 12 000 para operar diez sedes. Cada sede tendría que dejar en promedio más de S/ 1 200 netos después de su gasto local para cubrir ese monto y dejar beneficio. Con diez sedes hipotéticas idénticas al depósito de Virú, la pérdida crediticia evitada sería S/ 13 500, el gasto local S/ 12 000 y el fijo S/ 12 000. El resultado bancario sería una pérdida neta de S/ 10 500. Al 5 % de margen neto, para cubrirla se necesitarían S/ 210 000 de saldo financiado adicional promedio durante un año. Conservando idénticos el costo fijo y el beneficio local de S/ 150 por sede, a treinta sedes aún faltarían S/ 7 500 y a ochenta se alcanzaría el equilibrio. Verificaremos costos de expansión y saturación antes de usar esa proyección.

**¿La protección atrae inversión?** Un comerciante puede aceptar un depósito por una semana y aun así postergar la compra de una congeladora si teme la siguiente inundación. Para estudiar ese efecto hay que saber cuánto durará la protección, con cuánto espacio podrá contar cada puesto, a qué precio y quién responderá por los bienes. Compararíamos pedidos, reapertura y compras de equipos con lo que cada negocio hacía antes y con negocios similares aún sin cupo. Registraríamos la temporada y los precios. Si hay más voluntarios que plazas, se puede sortear el orden de acceso entre participantes comparables. Recogeríamos intenciones en dos días y luego comprobaríamos facturas, entregas y equipos instalados. Si un proveedor compra una cámara de frío, esa inversión se cuenta por separado de su aporte a una barrera y del margen que gana la Caja.

## Prueba de la automatización

**Cuándo conviene usar datos a escala.** Para tres mercados bastan una tabla, los avisos de SENAMHI y la verificación local. Para varias regiones, el trabajo que crece es cruzar años de precipitación satelital con cuencas, avisos y episodios de cierre. Proponemos resumir IMERG por cuenca y ventana de lluvia, conservar la hora en que el dato estuvo disponible y contrastarlo con estaciones e incidentes locales. IMERG estima lluvia; la inundación de un puesto depende además de su exposición y drenaje. Conservaríamos esta capa de big data si, en episodios reservados y al mismo presupuesto, añade horas útiles para instalar medidas o mejora la selección y cubre su costo de operación. [Avisos oficiales de SENAMHI](https://www.gob.pe/9323-consultar-los-avisos-meteorologicos-mas-recientes-en-peru) · [Descripción del producto IMERG de NASA](https://gpm.nasa.gov/data/imerg)

**Criterio para incorporar el agente.** En la etapa presencial, dos personas transcribirían 20 documentos anonimizados o ficticios con distintos formatos. Incluiríamos borradores, vencimientos, fechas ausentes y aportes sujetos a condiciones. Compararíamos el llenado manual con la lectura asistida y el mismo cotejo humano. Registraríamos aciertos de mercado, importe y vigencia, minutos totales de revisión y costo por expediente. Como meta inicial, exigiríamos coincidencia en los tres campos en al menos 18 de 20, cero aportes improcedentes aceptados y menor tiempo total. Superar la prueba justificaría un piloto supervisado. El resto del sistema funciona con la plantilla si la lectura automática falla.

**Decisión y responsables.** El aviso inicia la revisión. La agencia verifica capacidad, cotización y condiciones físicas. Si un proveedor cambia su carta, se versiona el expediente y se recalcula el plan antes de la decisión. Riesgos aprueba o reserva los fondos. La asociación registra qué lotes se protegieron. Para la Caja mediríamos la pérdida crediticia a doce meses y para los comerciantes, la merma y los días de cierre. El ejercicio de 48 horas mide preparación y evidencia disponible.

## Fuentes verificables

- INEI distingue puestos fijos y puestos en funcionamiento. Las páginas impresas 103 y 107 identifican respectivamente el mercado Luis Alberto Sánchez en Virú y el Modelo y José Balta en Chiclayo. [Directorio de mercados · Virú](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=103) · [Directorio · Chiclayo](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=107)
- La Municipalidad Provincial de Chiclayo publicó una propuesta de plan de contingencia que prioriza once mercados, incluidos el Modelo y José Balta. Esta lista orienta la selección y el cruce de intervenciones con el municipio. [Plan municipal para mercados de Chiclayo](https://www.gob.pe/institucion/munichiclayo/noticias/1413591-para-aprobacion-elaboran-plan-de-contingencia-y-continuidad-operativa-para-proteger-a-los-mercados-ante-la-ocurrencia-de-el-nino-costero)
- CENEPRED documenta peligro de inundación pluvial en California, Puente Virú y Zaraque. ENFEN mantenía la alerta de El Niño Costero el 13 de noviembre de 2026. La seguridad del depósito y de las rutas se comprueba en terreno. [Evaluación de CENEPRED](https://sigrid.cenepred.gob.pe/sigridv3/documento/4101) · [Comunicado ENFEN 20-2026 reproducido por INDECI](https://portal.indeci.gob.pe/wp-content/uploads/2026/11/BOLET%C3%8DN-INFORMATIVO-MONITOREO-DE-PELIGROS-Y-PERSPECTIVAS-N%C2%B0320-del-16-11-2026.pdf)
- PRODUCE anunció S/ 4 millones para medidas en 87 mercados de cinco regiones del norte. Corresponde verificar la obra y su ejecución en cada sede antes de atribuirle beneficios adicionales a la Caja. [Anuncio de PRODUCE](https://pndp.produce.gob.pe/noticias/produce-destina-s-4-millones-para-proteger-87-mercados-de-abastos-del-norte-frente-al-fenomeno-el-nino/)
- El expediente RIE-01 plantea anticipar riesgo y proteger continuidad y cartera. Las bases piden declarar los desarrollos previos y construir funcionalidad sustantiva durante la etapa presencial. [Expediente del equipo](https://cajathon.cajatrujillo.com.pe/equipos/#expedientes) · [Bases del certamen](https://cajathon.cajatrujillo.com.pe/bases/)
