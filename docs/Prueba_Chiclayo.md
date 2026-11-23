# Qué decidiría Caja Trujillo antes de la lluvia en Chiclayo

Imagina que integras el comité de Riesgos el **2 de abril de 2025 a las 00:00, hora peruana**. SENAMHI acaba de emitir el aviso 103 y quedan 24 horas para el inicio de su vigencia. Tienes **S/ 1 200** y dos expedientes. Puedes elevar la mercadería en el Mercado Modelo, financiar una barrera en el mercado José Balta o reservar los fondos. La hora del comité, los créditos y los expedientes son ficticios.

**Antecedente financiero.** Para reproducir esta prueba, abre el puerto privado **8000** y añade `/prueba-chiclayo.html` a su dirección. En esa pantalla, cambia de **«Sin aporte»** a **«Solo carta»**, después a **«Carta y ficha técnica»** y finalmente a **«Quedan 23 horas»**. También puedes revisar las cuentas en la pestaña **Decisión** del Excel y cambiar los valores amarillos en **Supuestos** o **Cartera**. [Abrir el Codespace privado](https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1) · [Abrir la ficha del Excel en GitHub](Comparacion_Chiclayo.xlsx)

## Qué información recibió el comité

SENAMHI emitió el aviso 103 el **1 de abril de 2025**, con vigencia del **3 a las 00:00 al 4 a las 23:59**. Chiclayo figuraba entre las provincias del mapa. El aviso llegó a naranja en parte del país. En el cruce con los polígonos diarios, los puntos referenciales del Modelo y José Balta figuran en **Nivel 1 ambos días**. Los mapas describen precipitación en un territorio. Para el ensayo fijamos una probabilidad ilustrativa del 25 % de inundación local en siete días para ambas sedes. El aviso no cuantifica esa probabilidad. [Aviso zonal](https://www.gob.pe/institucion/senamhi/informes-publicaciones/6709709-aviso-meteorologico-n-103-2025-dz2) · [Mapa del 3 de abril](https://www.senamhi.gob.pe/mapas/mapa-avisos-meteorologicos/index.php?av=103&nl=3&mp=1&fc=2025) · [Mapa del 4 de abril](https://www.senamhi.gob.pe/mapas/mapa-avisos-meteorologicos/index.php?av=103&nl=3&mp=2&fc=2025)

Las cuatro consultas geográficas quedan disponibles con coordenadas, fecha e identificador de polígono. [Cruce reproducible de los dos mercados](fuentes/Aviso_103_Chiclayo.md)

En marzo de 2023 ya se habían documentado dificultades en el acceso de la calle Arica y el abastecimiento del Modelo. El antecedente justifica examinar esa sede. La reducción del daño que producirían los estantes sigue siendo una hipótesis. [Testimonio de los comerciantes](https://laindustriadechiclayo.pe/noticia/1679428923-se-restablece-ingreso-de-mercaderia-tras-lluvias)

| Expediente simulado | Cartera | Medida | Precio y tiempo | Pérdida de crédito que evitaría¹ |
|---|---:|---|---|---:|
| Modelo de Chiclayo | 8 créditos · S/ 150 000 | Elevar existencias en estantes | S/ 900 · 6 h | S/ 825 |
| Mercado de Abastos José Balta | 7 créditos · S/ 130 000 | Instalar una barrera en un acceso verificado | S/ 1 400 · 24 h | S/ 780 |

¹ Estimación a 12 meses ponderada por el riesgo hipotético de inundación durante siete días. El cálculo multiplica el saldo, la fracción que se perdería en un impago, la probabilidad local y la reducción del impago si la medida funciona. El modelo deriva esa reducción de dos supuestos por medida, la merma de inventario y los días de cierre. Reservar el dinero tiene un beneficio **incremental** de cero frente a esperar. La pérdida crediticia de fondo sigue existiendo.

## Cuatro decisiones bajo las mismas condiciones

Cada método puede financiar **como máximo una medida**. Todos comprueban precio, horas y ficha técnica. La ficha del Modelo se supone verificada. **Excel por saldo** representa una regla posible de trabajo que prioriza el mercado viable con mayor saldo. **Excel completo** y **Vigía** eligen el mayor beneficio positivo entre las opciones admisibles. Si ninguna cumple, reservan el dinero. La práctica habitual de la Caja debe confirmarla su equipo.

| Qué cambia | Excel por mayor saldo | Excel con revisión completa | Vigía |
|---|---|---|---|
| Sin aporte y sin ficha de Balta · 24 h | Modelo · −S/ 75 | Reservar · S/ 0 | Reservar · S/ 0 |
| Aporte firmado de S/ 1 100, ficha pendiente · 24 h | Modelo · −S/ 75 | Reservar · S/ 0 | Reservar · S/ 0 |
| Aporte firmado y ficha verificada · 24 h | Modelo · −S/ 75 | José Balta · +S/ 480 | José Balta · +S/ 480 |
| Misma documentación · quedan 23 h | Modelo · −S/ 75 | Reservar · S/ 0 | Reservar · S/ 0 |

**Cuánto perdería la Caja en conjunto.** Si reserva, la pérdida crediticia esperada de los 15 préstamos suma **S/ 9 320**. Con estantes en el Modelo, baja a S/ 8 495 y la Caja gasta S/ 900: **S/ 9 395** en total. Con la barrera cofinanciada y viable en Balta, baja a S/ 8 540 y la Caja gasta S/ 300: **S/ 8 840** en total. La columna de beneficio muestra el cambio respecto a S/ 9 320.

En el Modelo, el precio supera en **S/ 75** el ahorro crediticio esperado. El comité podría pedir otra cotización. Con el riesgo supuesto, un precio inferior a **S/ 825** dejaría un beneficio bancario positivo. En Balta, el proveedor simulado cubre S/ 1 100 de los S/ 1 400. La Caja pagaría **S/ 300** y conservaría **S/ 480** de los S/ 780 esperados. Con esa cotización, el riesgo local tendría que superar aproximadamente **9,62 %** para justificar el gasto, manteniendo los demás supuestos. La barrera ocupa las 24 horas completas y cualquier demora impide terminarla. Un comité real tendría que definir cuánto margen operativo exige.

**La decisión social merece su propia columna.** Si se ejecutaran los estantes, el Modelo conservaría en promedio **S/ 3 500** en existencias. La barrera de Balta conservaría **S/ 2 812,50** según este mismo ejercicio. Si la Caja persigue un objetivo social explícito, podría justificar el pequeño costo neto del Modelo o buscar cofinanciamiento. La prueba puntúa el resultado financiero del comité y muestra por separado el valor para los puestos. Los ingresos por compras futuras, la inversión externa adicional y los gastos de coordinación se han fijado en cero.

<details>
<summary>Después de decidir, abrir el desenlace real</summary>

El **3 de abril a las 09:59**, RPP informó desde el Mercado Modelo que el agua había entrado al sector de verduras. Un comerciante contó **32 puestos inundados en su sector**. Esta crónica se mantuvo fuera de los cálculos. Confirma que hubo afectación en el Modelo. No establece pérdidas en soles, afiliación a la Caja, eficacia de los estantes ni el desenlace de José Balta. Que una simulación seleccione a José Balta ilustra una decisión condicionada a la evidencia y el cofinanciamiento. No acredita que allí se hubiera evitado más daño en abril de 2025. [Crónica de RPP](https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048)

</details>

## Qué se probó y qué falta medir

Para comprobar qué sucede cuando cambia el alcance de un aviso, también revisamos el siguiente que mencionó Chiclayo. La provincia aparece el 8 y 9 de abril y sale el 10. Este contraste respalda una prueba de actualización documental para la presencial. [Aviso 112 y seis consultas oficiales](fuentes/Segundo_aviso_Chiclayo.md)

Las fórmulas del Excel y el cálculo de Vigía coincidieron en las cuatro decisiones. Los **S/ 555** del tercer escenario son la diferencia entre usar dos criterios distintos bajo supuestos simulados. La automatización todavía debe ganarse su lugar frente a una buena hoja de cálculo. Una mejor predicción del impago requeriría datos y validación independientes.

Durante la presencial daremos a dos revisores casos nuevos con importes y plazos distintos. Uno empezará con Excel completo y el otro con Vigía. Intercambiarán herramientas en una segunda ronda con expedientes equivalentes que todavía no hayan visto. Se fijarán antes el resultado de referencia y las condiciones de descarte. El cronómetro correrá desde la entrega del aviso y los documentos hasta que el revisor entregue una decisión con su motivo. Contaremos minutos, decisiones correctas sobre el total y ofertas vencidas, inviables o sin ficha aceptadas sobre el total de casos de control. La hoja **Decisión** contiene renglones para anotar la prueba. [Desarrollo previsto para la presencial](Concepto_24.md)
