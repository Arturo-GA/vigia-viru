# Vigía Virú · Inversión preventiva en mercados

**RIE-01 · Microfinanzas resilientes al clima**

**Cuándo presentar.** Preparar el concepto para el 24 de noviembre. El 21 de noviembre, la pestaña «Concepto de solución» del portal del equipo anunciaba la apertura para el miércoles 25 y el cierre para el jueves 26 de noviembre de 2026. Las bases publicadas conservan el calendario anterior. El formulario aún estaba cerrado y sus límites de caracteres no eran visibles. Los ocho textos siguientes corresponden a los componentes exigidos en la sección 3.3 de las bases. [Portal del equipo](https://cajathon.cajatrujillo.com.pe/equipos/) · [Bases oficiales](https://cajathon.cajatrujillo.com.pe/bases/)

## Problema abordado

Dos mercados pueden recibir el mismo aviso de lluvias y necesitar decisiones distintas. Un puesto con mercadería a ras del suelo puede perder el capital para comprar el siguiente lote. Si varios puestos financiados paran a la vez, la Caja también podría recuperar menos de sus créditos. Antes de que se interrumpa el acceso, el comité de Riesgos necesita decidir dónde conviene gastar un presupuesto limitado, qué medida llegaría a tiempo y cuándo guardar ese dinero para otra intervención.

## Concepto de solución

Vigía Virú compara mercados y estima cuánto perderían los comerciantes y la Caja con cada medida. El comité sitúa los negocios en un mapa, fija presupuesto y plazo y compara un depósito temporal compartido, estantes elevados, una barrera desmontable y la opción de esperar. Elige una combinación de medidas, revisa sus supuestos y pide verificación a la agencia. Para un depósito, la asociación confirma quién lo usaría, qué lotes se pueden mover y cuánto espacio requieren. El proveedor confirma ubicación segura, acceso, custodia y precio. El comité autoriza el gasto una vez comprobadas esas condiciones.

## Impacto esperado

En el escenario ilustrativo del mercado Luis Alberto Sánchez de Virú, 15 clientes tienen S/ 180 000 en créditos y 20 comerciantes podrían usar un depósito. Con una probabilidad local supuesta de inundación del 30 % en siete días, la pérdida crediticia esperada a doce meses pasa de S/ 6 300 a S/ 4 950. El depósito cuesta S/ 1 200, por lo que la Caja gastaría o perdería en total S/ 6 150 y ahorraría S/ 150 netos en promedio. Para los comerciantes, la pérdida esperada de mercadería baja de S/ 4 500 a S/ 2 250. Mediremos además cuántos reabren, cuándo vuelven a comprar y a qué valor. Son hipótesis de simulación que el piloto debe contrastar.

## Enfoque tecnológico

El modelo de IA aprende con ejemplos sintéticos cómo cambian las probabilidades de impago cuando se pierde inventario y se alargan los cierres. Para cada medida estima el riesgo con y sin intervención bajo los mismos escenarios. Los cambios de daño y cierre que atribuimos a cada medida son supuestos explícitos. El sistema traduce ese riesgo a soles con el saldo expuesto y la fracción que quedaría sin recuperar. Un optimizador separado prueba combinaciones de mercado y medida y busca el mayor ahorro neto de la Caja dentro del presupuesto y del plazo. El comité puede comprobar qué supuesto cambiaría la decisión. La estimación se calcula para grupos de negocios y sirve para asignar presupuesto preventivo.

## Tecnología preexistente

Presentamos como trabajo previo del equipo un simulador web con 30 negocios ficticios repartidos entre Luis Alberto Sánchez, Modelo de Virú y Central de Chao. Incluye mapa referencial, comparación de medidas, regresión entrenada y evaluada sobre escenarios sintéticos y selección de un plan. El equipo desarrolló el código. El directorio de mercados del INEI, la evaluación de inundación de CENEPRED y los comunicados de ENFEN son referencias públicas de terceros. Los saldos, el inventario, los puntos de negocios, las probabilidades y las cotizaciones del simulador son ilustrativos. El pronóstico regional de ENFEN contextualiza el ejercicio y la probabilidad local se ensaya por separado.

## Funcionalidad crítica

Durante la etapa presencial construiremos la importación de una tabla agregada por mercado, con validaciones de unidades y campos faltantes. Incorporaremos un episodio histórico independiente para reconstruir la decisión con la información disponible antes del evento. Bajo el mismo presupuesto compararemos la asignación por aviso distrital, la priorización por saldo expuesto y la recomendación del modelo con costos y plazos. Registraremos el plan que elige cada método, cuántos negocios podría cubrir a tiempo y el beneficio neto simulado. Si conseguimos cierres, daños o pagos observados, los contrastaremos por separado con las estimaciones y reportaremos los faltantes.

## Nivel de desarrollo esperado

El primer día verificaremos el episodio histórico, recogeremos precios y capacidad de dos proveedores si están disponibles y construiremos el importador. El segundo día ejecutaremos la comparación y entregaremos al comité una ficha reproducible con los insumos, el presupuesto, las alternativas y la condición que cambia la decisión. Para explorar si proteger inventario estimula la inversión, invitaremos a comerciantes a mostrar voluntariamente su último pedido y a indicar qué pedido harían al mismo precio con un cupo concreto de depósito. Distinguiremos declaraciones, reservas y pedidos confirmados por proveedor. A 30 días verificaríamos compras efectivas y compararíamos su cambio con negocios similares aún sin cupo. Con dos días solo podemos medir adopción inicial.

## Factibilidad y dependencias

Podemos empezar con datos públicos y cartera ficticia. A la Caja solicitamos, si está disponible, una tabla sin identificadores por mercado o zona con cantidad de créditos, saldo total y tasa histórica de impago con su horizonte. Solicitamos también una regla presupuestal y quién autorizaría una intervención colectiva. El despliegue requeriría conformidad de la Caja y de la administración del mercado, una cotización vigente y verificación local de seguridad, capacidad y tiempo de ejecución. Para escalar, cada mercado debe aportar su propia exposición y sus costos. Mediremos personas realmente inscritas y lotes trasladados antes de extrapolar cobertura.

## Resumen para un campo único

Vigía Virú ayuda al comité de Riesgos de Caja Trujillo a decidir en qué mercados invertir antes de una inundación. Una IA estima cómo la merma de inventario y los días de cierre podrían afectar la capacidad de pago. Un optimizador compara depósito temporal, estantes, barrera y espera dentro del presupuesto disponible. En un escenario simulado de Virú, un depósito de S/ 1 200 baja la pérdida crediticia esperada de S/ 6 300 a S/ 4 950 y deja S/ 150 de ahorro neto a la Caja. Veinte comerciantes evitarían en promedio S/ 2 250 de merma. El comité puede cambiar los supuestos y decidir que conviene esperar. En la etapa presencial contrastaremos la recomendación con una regla distrital y otra por saldo expuesto, precios locales y evidencia de pedidos. La demo funciona con datos públicos y una cartera sintética.

## Cómo defender el caso de Virú

| Pregunta del jurado | Respuesta |
|---|---|
| ¿De dónde sale S/ 6 300? | Saldo S/ 180 000 × fracción irrecuperable 50 % × probabilidad media de impago 7 %. Ese 7 % resulta de ponderar 4 % sin inundación y 14 % con inundación con pesos de 70 % y 30 %. |
| ¿Por qué S/ 6 150 con depósito? | El riesgo de impago en caso de inundación baja de 14 % a 9 % en el ejemplo. El promedio ponderado baja a 5,5 %. S/ 180 000 × 50 % × 5,5 % da S/ 4 950. La Caja paga los S/ 1 200 de prevención aunque no ocurra el evento. |
| ¿Cuándo convendría esperar? | Con los demás supuestos fijos, el depósito requiere más de 26,67 % de probabilidad local de inundación para dar ahorro. Al 30 %, el precio máximo que equilibraría el gasto es S/ 1 350 o la reducción mínima de impago en caso de inundación es 4,44 puntos porcentuales. El excedente de S/ 150 es pequeño frente a la incertidumbre. |
| ¿Cómo se llega a S/ 2 250 de beneficio para comerciantes? | S/ 30 000 de mercadería expuesta × 30 % de probabilidad del evento × descenso supuesto del daño de 50 % a 25 %. Es mercadería conservada. El retorno de la Caja se calcula por separado. |
| ¿Cuál es el alcance? | INEI contó 107, 130 y 180 puestos funcionando en 2016 en los tres mercados. Los 417 puestos son una referencia histórica de escala. La demo representa 30 clientes ficticios. El ejemplo de depósito cubre a 20 comerciantes en un mercado, incluidos 15 clientes simulados. El piloto contaría participantes únicos, valor trasladado y quién recibe efectivamente el beneficio. |
| ¿Cómo evitar atribuir crecimiento a la prevención sin evidencia? | Registrar compras anteriores, pedido previsto, precio y estacionalidad. Contrastar con pedidos efectivamente aceptados y entregados. Si los cupos son escasos, una asignación por sorteo entre voluntarios igualmente elegibles permite comparar grupos sin condicionar el crédito. El seguimiento de pagos vendría después. |

## Fuentes para sustentar la presentación

- El directorio del INEI, página impresa 103, identifica los tres mercados y distingue puestos fijos de puestos que funcionaban en 2016. [Directorio Nacional de Mercados de Abastos](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=103)
- La evaluación de CENEPRED documenta exposición a inundación pluvial en California, Puente Virú y Zaraque. El emplazamiento y las rutas de un depósito concreto requieren verificación en terreno. [Evaluación distrital](https://sigrid.cenepred.gob.pe/sigridv3/documento/4101)
- El comunicado de ENFEN del 13 de noviembre de 2026 mantiene la alerta de El Niño Costero y describe su posible persistencia. Sirve para preparar medidas y consultar avisos locales durante la ventana de activación. [Comunicado ENFEN 20-2026](https://enfen.imarpe.gob.pe/download/comunicado-oficial-enfen-n-20-2026/)
- El expediente RIE-01 incluye referencias geográficas, económicas, climáticas y crediticias. Las bases piden declarar el trabajo previo y desarrollar funcionalidad sustantiva durante la etapa presencial. [Portal de expedientes](https://cajathon.cajatrujillo.com.pe/equipos/#expedientes) · [Bases del certamen](https://cajathon.cajatrujillo.com.pe/bases/)
