# Cómo demostrar que Vigía mejora una decisión de Riesgos

La primera demo permite resolver un ejercicio en forma independiente, ver la decisión de referencia y cambiar la evidencia. Una jugada acertada demuestra que comprendimos ese caso. Para atribuir una ventaja a Vigía hay que compararlo con profesionales que tengan la misma información y observar si alguna oportunidad adicional llega a tiempo.

## Prueba de dos minutos para el equipo

1. Da a un integrante la demo en su estado inicial y pide que elija qué grupo verificaría con un solo cupo. Puede reservarlo si ninguna opción se puede ejecutar. Que lea las fichas y registre su elección antes de revelar el resultado.
2. Revisa su decisión junto a la referencia. ¿Había un grupo con dependencia histórica pero sin confirmación actual? ¿El proveedor se había adelantado? Si hay empate, regístralo.
3. Cambia el estado del camión a despachado. Señala cuál es la diferencia entre seguir expuesto y poder cambiar un pedido. Repite con poco inventario y con una segunda entrega que aún dependa de la vía interrumpida.
4. Pide que elija un texto para el lector local. Inspeccionen el fragmento y el estado que propone antes de aplicarlo. Al probar una reapertura, fíjense qué grupo cambia y por qué. Anoten los textos ambiguos o mal clasificados para la prueba posterior.

## Cinco preguntas de jurado

| Perfil | Pregunta a responder en vivo | Evidencia necesaria |
|---|---|---|
| Riesgos | ¿Cómo cambia una prioridad con una sola verificación disponible? | Mostrar evidencia vigente, plazo útil y grupo seleccionado antes y después de la actualización. |
| Comerciante | ¿Podría perder una venta si acepto dividir el despacho? | Revisar existencias, costo de una segunda entrega, plazo y decisión voluntaria por cada pedido. |
| Operaciones | ¿Quién puede verificar o actuar cuando queda poco tiempo? | Identificar contacto y responsable. Descontar el tiempo de verificar y ejecutar. Registrar quién ya alertó al grupo. |
| Datos e IA | ¿Qué aporta leer el parte frente a buscar palabras y aplicar reglas? | Un documento desconocido con cita, un caso de abstención y una comparación con idéntico cruce de grupos y sin el lector aprendido. |
| Implementación y jurado técnico | ¿Cuál es el avance presencial? | Declarar demo y lector actuales como previos. Importar un archivo externo reservado y asociar sus versiones, fuente y hora; demostrar el cambio en vivo y exportar el expediente. |

## Diseño de comparación presencial

### Qué ocurrió en la primera revisión del prototipo

Cinco perfiles de jurado simulados con IA revisaron la primera demo. El ejercicio utilizó una cartera ficticia. La prueba ciega de escritorio entregó solo las fichas y la regla de asignación a otra IA en rol de analista. Encontró el vínculo indirecto del Modelo y coincidió con Vigía en las dos decisiones. Como resultado de esa prueba, el expediente ahora pregunta por separado qué vínculos vio el participante y a qué grupo asignaría el cupo.

| Revisión | Cambio y comprobación |
|---|---|
| Riesgos | Un pedido ya despachado cierra la opción de modificarlo. Los 8 mayoristas y 6 minoristas siguen expuestos al tramo. Se comprobó la reasignación y la reserva del cupo en escenarios vencidos o con evidencia contradictoria. |
| Comerciante | Se explicita que cada comerciante puede decidir si participa. La agencia debe contrastar existencias, costo y condiciones. El caso permite mantener el pedido para evitar un faltante. Para el piloto, validar el texto de contacto con la Caja y explicar el alcance de la consulta antes de pedir información. |
| IA y evaluación | El lector confundía propuestas con hechos. Se incorporaron comprobaciones de alcance, una gramática de afirmaciones completas y cotejo humano. El primer lote pasó de 5 a 13 criterios cumplidos entre 14 frases. En el lote inédito cumplió 12 de 14, reconoció 3 de 5 estados claros y se abstuvo en los otros dos. Cero aperturas o cierres categóricos equivocados en ese lote. Los resultados describen solo estas frases de práctica. |
| Implementación | El puerto 8000 y el cuaderno guardado abren el expediente. El concepto declara la primera demo como previa y reserva un avance técnico verificable para la presencial. |
| Usabilidad | Al mover el control del camión al propio resultado, se verificó el cambio de prioridad y el foco de lectura en Chrome a 320, 375 y 1280 píxeles. Tras revelar cualquier escenario de la cartera, las siguientes elecciones se etiquetan como práctica. |

Las [frases y expectativas](../herramientas/casos_lector.json) permiten repetir el control con `node herramientas/probar_expediente.cjs`. Las 28 frases se han publicado después de la revisión. Un ensayo posterior de generalización necesita otro lote reservado. El consentimiento de comerciantes, la anticipación frente al canal habitual y el ahorro crediticio quedan pendientes de un piloto.

### Ensayo con usuarios

Una persona que no desarrolle el lector reserva episodios completos y define con un revisor qué tramos y decisiones pueden comprobarse. Evitar que partes del mismo evento se usen para preparar y evaluar el clasificador. Si una hora no es verificable, el caso queda identificado como tal. Incluir cierre, reapertura parcial, parte contradictorio, grupo sin relación confirmada, pedido ya despachado y falta de inventario.

Los participantes reciben las mismas fuentes, reglas, mapa, reloj y cupo. Alternan casos equivalentes usando el proceso habitual y Vigía sin repetir el mismo desenlace. Los resultados deben identificar por separado a los participantes reales y a la referencia de reglas. Incluir oportunidades detectadas a tiempo sobre el total evaluable, falsas intervenciones, oportunidades omitidas, abstenciones, empates y minutos hasta la decisión. Un mismo cierre que afecta muchos negocios cuenta como un episodio para medir desempeño.

**Señal para continuar.** Como umbral interno en el ensayo pequeño, proponemos cero acciones sugeridas en controles inviables y por lo menos una oportunidad adicional o una decisión incorrecta corregida a tiempo frente al comparador más fuerte. Un empate también es un resultado útil. Después se puede abrir un piloto en observación para registrar cuándo se entera el proveedor y cuándo podría reaccionar una agencia.

## Qué pedir al Owner

«¿Con qué precisión puede identificar Riesgos el mercado y el giro del negocio? ¿La procedencia del abastecimiento se registra en algún campo utilizable? ¿A qué área llegaría una verificación colectiva y qué registro permitiría comprobar cuándo se recibió y se resolvió?»

Las bases reservan 35 % de la nota final para impacto y 35 % para funcionalidad y validación técnica. Además, la funcionalidad crítica debe alcanzar al menos 3 de 5 y el equipo debe acreditar un desarrollo nuevo o una adaptación sustantiva durante las jornadas. [Bases, secciones 3 a 5](https://cajathon.cajatrujillo.com.pe/bases/)
