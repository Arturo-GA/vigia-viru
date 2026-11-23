# ¿En qué tramos financiar una verificación preventiva?

Esta prueba simula la decisión de reservar diez verificaciones mensuales, cada una en un sector conocido de cinco kilómetros. El objetivo es anticipar sectores donde Provías Descentralizado documentará un desborde, huaico o atención por nieve o granizo. La unidad es un sector en un mes. Acierto significa que ocurrió al menos una de estas incidencias. La inspección, su costo, la dependencia logística del cliente y el daño evitado siguen sin medirse.

## Resultado en provincias donde opera Caja Trujillo

Se vuelven a ordenar los candidatos dentro de las provincias con oficina de CMAC Trujillo y créditos directos positivos reportados a la SBS en septiembre del año anterior. La presencia de la oficina indica dónde se contabiliza crédito. Identificar a clientes que dependen de una carretera exige otra fuente.

| Meses de prueba | Verificaciones por método | Sectores-mes elegibles que sufrieron incidencia | Regla de recurrencia | Regresión logística |
|---|---:|---:|---:|---:|
| 2024 | 120 | 3 | 0 | 0 |
| 2025 | 120 | 5 | 2 | 1 |
| Enero–octubre de 2026 | 100 | 2 | 1 | 1 |
| Total | 340 | 10 | 3 | 2 |

Los métodos empataron 33 meses. En marzo de 2025, la regla ubicó en séptimo lugar el sector km 5–10 de la JU-106. Provías documentó un huaico el 7 de marzo en el km 5+940 de San Ramón, Chanchamayo, ficha 36479. El modelo dejó fuera ese sector. Los dos aciertos del modelo también figuraban en la lista de la regla. Con tres o cinco cupos mensuales, el resultado cambia a dos aciertos del modelo y uno de la regla. Son pocos casos para justificar una inversión bancaria.

## Qué cambia al mirar el registro completo

La capa cubre 62 códigos de ruta en 15 departamentos. En su cobertura completa, tomando diez cupos mensuales, el modelo encontró 26 de los 62 sectores-mes hidrometeorológicos elegibles. La regla de referencia encontró 19. El año 2024 dio 10 frente a 7, 2025 dio 10 frente a 8 y enero–octubre de 2026 dio 6 frente a 4. La mejor de las cuatro reglas mirando el período de prueba a posteriori dio 23. El modelo ganó en cinco meses, empató en 28 y perdió en uno frente a la regla seleccionada previamente. Hubo 87 sectores-mes afectados en total. Los 25 restantes carecían de fichas históricas oportunas, de modo que ningún método podía elegirlos.

En una sensibilidad que incluye derrumbes grandes, pérdidas y erosiones de plataforma, los árboles alcanzaron 72 aciertos y la regla de vecinos 48 sobre el registro completo. En provincias con oficina bancaria se obtuvo 28 frente a 26 con los métodos seleccionados en desarrollo. Una regla alternativa de recencia logró allí 32. Estas causas adicionales pueden tener distintos orígenes.

## Diseño y límites

1. Se agrupa por código de ruta y por la progresiva inicial en intervalos de 5 km. Se excluye el mes incompleto del último evento observado. Las fichas incluyen sucesos desde el 8 de enero de 2020 hasta el 11 de noviembre de 2026. Los códigos de tipo y la clase EV proceden del dominio de la capa de Provías.
2. El primer día de cada mes se considera el historial que, según las fechas de ocurrencia y reporte de cada ficha, ya se conocía siete días antes. El modelo usa recencia, estación, densidad de fichas en el mismo corredor y en sectores contiguos, entre otros campos documentados en el código. Se utiliza la fecha operativa de la capa. La fecha histórica exacta de publicación de cada versión del servicio no está disponible.
3. Se calculan cuatro reglas de analista programadas y dos modelos, regresión logística con regularización y árboles con potenciación por gradiente. Cada familia elige su candidato en 2023 y conserva el criterio hasta octubre de 2026. Los pesos del modelo se reestiman anualmente con la información que habría estado reportada al corte. En caso de empate entre métodos en 2023 se aplica un orden fijo. En el ámbito de oficinas, todos empataron con un solo acierto durante desarrollo para el objetivo principal.
4. El presupuesto principal es diez sectores cada mes, con igual coste asumido. Un sector puede volver a ser seleccionado en meses posteriores. Un sector con varias fichas en el mismo mes cuenta una vez. Las visitas físicas, los días de interrupción y los beneficios en soles no se simularon. No hubo concurso con analistas humanos y las reglas no usaron avisos de SENAMHI ni conocimiento local.
5. La capa refleja el ámbito de proyectos atendidos por Provías Descentralizado. Un cero significa ausencia de ficha coincidente en este servicio. No descarta que el tramo sufriera un evento. La frecuencia de reportes y los cambios de proyectos pueden generar parte de la señal.

## Reproducción

Desde la carpeta extraída, con Python 3.12 y las bibliotecas de `requirements.txt`, ejecutar ambos comandos. Se adjuntan los insumos públicos congelados para evitar que las revisiones del servicio cambien el resultado.

```text
python evaluar.py insumos/provias_viales.json insumos/sbs_agencias_sept.csv resultados
python resumir.py insumos/provias_viales.json resultados
```

En `resultados/`, `resumen.csv` da los cortes anuales, `desacuerdos.csv` identifica cada incidencia realmente registrada que solo alcanzó uno de los dos métodos principales, `selecciones.csv.gz` incluye las listas mensuales y `sensibilidad.csv` los otros presupuestos. `aciertos.csv` incluye todas las reglas y modelos.

La capa y su diccionario provienen de https://gis.proviasdes.gob.pe/server/rest/services/Emergencias_Viales_1/MapServer/0 . Se puede exportar la capa con la operación Query, where=1=1, outFields=*, returnGeometry=false y f=json. La huella SHA-256 de la instantánea de fichas es fe0b0c90cbadeca13ecc518d441eeccc2f806f0f12c1e8c5b21ad3a974cbdec6. La de la extracción SBS es d1175e53d8081660b5b922cb03e1a2b433e66c14b5a0cc88f66634304a8c8056. La tabla `insumos/sbs_fuentes.csv` incluye las direcciones y huellas de los Excel oficiales. Ejemplo de la fuente que delimita 2024: https://intranet2.sbs.gob.pe/estadistica/financiera/2023/Setiembre/C-1234-se2023.XLS .
