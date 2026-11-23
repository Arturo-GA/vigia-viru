# Vigía | Una interrupción puede afectar a varios mercados

**Concepto para RIE-01 · Microfinanzas resilientes al clima**

## 1. Problema que abordamos

Dos negocios de mercados distintos pueden abastecerse del mismo corredor. Una interrupción pondría en riesgo mercadería y ventas en ambos, incluso cuando en sus locales no llueve. La cartera agregada por distrito puede ocultar esa dependencia. Para actuar, Riesgos necesita saber qué grupos comparten la exposición, a cuáles ya avisó su proveedor y dónde aún hay un pedido modificable.

## 2. Solución y usuario

Vigía ayuda a Riesgos a decidir qué grupo verificar primero con el personal y el tiempo disponibles. Un parte vial, la procedencia del producto y las condiciones del pedido respaldan la revisión. La agencia o asociación confirma la relación comercial actual. El proveedor verifica hasta cuándo puede modificar la entrega, a qué costo y con qué alternativa viable. Cada comerciante decide mantener o fraccionar su propio pedido. Si el despacho ya salió, la exposición sigue en el expediente y la oportunidad de modificar ese lote se cierra.

## 3. Impacto esperado

El indicador propuesto es **grupos con una oportunidad confirmada detectados mientras aún hay tiempo para actuar, con el mismo número de verificaciones**. Registrar también errores, tiempos, abstenciones y casos sin desenlace verificable. En la muestra de una investigación de 2019, 15 de 30 mayoristas de papa de Moshoqueque indicaron Cutervo como procedencia. El estudio describe ventas desde Moshoqueque a los mercados Modelo de Chiclayo y Lambayeque. Esto respalda el mecanismo de exposición compartida. Para saber cuántos clientes actuales involucra se necesitarían vínculos vigentes. [UNPRG, tabla 5 y canales de comercialización](https://repositorio.unprg.edu.pe/handle/20.500.12893/10951?show=full)

## 4. Enfoque tecnológico

La primera demo usa un lector experimental local que clasifica fragmentos de partes de un corredor a partir de ejemplos de lenguaje. Comprueba el tramo y las condiciones antes de aplicar una interpretación. Un cruce de relaciones y reglas explícitas decide qué verificar, usando hora límite, tiempo de revisión, estado del despacho y evidencia. La selección humana puede coincidir con la referencia de reglas completas. La propuesta para la presencial añade la ingestión de un documento externo y el seguimiento de sus revisiones, con fuente y fecha de publicación.

## 5. Componentes preexistentes

El equipo aporta esta primera demo, sus escenarios y su lector de texto local, la interfaz de prueba para un usuario, el cuaderno de Codespaces y el simulador financiero anterior. Las fichas precargadas del ejercicio son sintéticas. Las fuentes históricas citadas conservan su autoría. La distribución usa la tipografía Roboto con su [licencia](../demo_viru/dist/media/Roboto-LICENSE.txt). Se identificará la revisión de partida y se anotará origen, licencia y uso autorizado de cualquier componente adicional. [Defensa y antecedentes](Defensa_Vigia.pdf)

## 6. Desarrollo nuevo en la presencial

El jurado podrá entregar un **archivo oficial previamente reservado y su actualización**. Construiremos la importación de un formato elegido con los mentores, extracción con cita y hora de publicación, y conciliación de versiones. El prototipo deberá distinguir cuándo dos partes hablan del mismo tramo y período, conservar los datos en conflicto y permitir la revisión de un analista. La actualización cambiará los grupos a verificar y permitirá exportar el historial y las razones de cada cambio. La prueba utilizará documentos que el equipo implementador no haya usado para preparar el lector.

## 7. Nivel de desarrollo al cierre

Un corredor, al menos dos grupos de cartera sintética y un caso de uso de extremo a extremo. La primera jornada se dedicará a la importación y vinculación de evidencias. En la segunda, a actualizaciones, revisión humana y ensayo ciego con los mismos documentos, tiempo y cupo para cada método. Entregaremos la demo funcional, resultados con denominadores, expediente exportado, documentación y commits de las jornadas. Ante una fuente ambigua el expediente debe señalar qué información resolvería el caso.

## 8. Factibilidad, dependencias y piloto

Desde Lima podemos construir el prototipo con fuentes públicas y grupos simulados. Para un piloto, preguntaríamos a Tecnología qué dato agregado identifica mercado, giro y procedencia, qué responsable recibe la derivación y cómo se registra su hora. El modelo de lenguaje, si se evalúa en la presencial, procesará únicamente los documentos permitidos por la Caja. La asociación valida las dependencias, sin recibir saldos personales. En una primera etapa el piloto solo observaría decisiones, pedidos modificables y hora de aviso del proveedor. Más adelante compararíamos ventas perdidas, merma, fletes y margen del comerciante y, por separado, pérdidas crediticias y costos de operación de la Caja. [Plan de prueba](Preparar_la_final.md)

**Demo interactiva privada**

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

**Bases y formulario del equipo**

https://cajathon.cajatrujillo.com.pe/bases/

https://cajathon.cajatrujillo.com.pe/equipos/#concepto
