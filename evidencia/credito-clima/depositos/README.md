# ¿Ayuda el clima a anticipar descensos de depósitos en tres provincias?

**Decisión en prueba.** Al empezar cada mes de enero a abril, Tesorería seleccionaría tres provincias para revisar el comportamiento de sus depósitos. Se evalúa cuánto del descenso mensual que realmente se observó estuvo en esas tres provincias. Situar un descenso por anticipado tiene valor si la Caja cuenta con una medida rentable que ejecutar. Este experimento evalúa únicamente la primera parte.

## Qué cambió en las decisiones

| Porcentaje del descenso observado en las tres provincias elegidas | 2019–22 | 2023–26 | Ene–abr de 2023, episodio de estrés predefinido |
|---|---:|---:|---:|
| Regla de mayor saldo, seleccionada en el desarrollo | 56,94% | 31,38% | 23,29% |
| Regla de volatilidad × saldo | 57,10% | 31,12% | 23,10% |
| Regla de tendencia y estacionalidad × saldo | 57,57% | 31,66% | 27,39% |
| Modelo con información bancaria | 57,04% | 31,89% | 27,53% |
| El mismo modelo con información bancaria y climática | 57,64% | 32,22% | 27,53% |

Agregar el clima cambió los integrantes de las tres plazas en **6 de 32 meses**. Identificó descensos mayores en cuatro meses, menores en uno e iguales en otro. En febrero de 2022 cambió Cajabamba, donde los depósitos bajaron en S/187 058, por Chachapoyas, donde bajaron en S/1 384 511. En febrero de 2019 cambió Sánchez Carrión, con una caída de S/889 963, por Jaén, con S/165 653. En las campañas de 2020, 2021, 2023 y 2025 mantuvo exactamente la misma selección cada mes. En abril de 2024 cambió un nombre, pero ninguno de los dos registró un descenso.

Los modelos localizaron descensos de S/208,67 millones con datos bancarios y S/210,85 millones al añadir clima, de S/431,88 millones de descensos mensuales acumulados en el universo medido. La mejora de **0,50 puntos porcentuales** se concentró en tres de ocho campañas. En enero–abril de 2026, el modelo con clima localizó S/0,49 millones, el criterio simple de mayor saldo S/1,90 millones y la regla de volatilidad S/3,18 millones. En el periodo exploratorio de 2017, la regla de tendencia y estacionalidad también superó a los modelos. El resultado constituye evidencia para investigar qué explica los cambios de depósitos; por sí solo no justifica asignar presupuesto preventivo.

## La comparación con un especialista en captaciones

La SBS también informa cuánto del saldo está a plazo y cuánto está denominado en moneda extranjera. Un equipo de Tesorería ya podría usar esa composición. Antes de abrir estas cuatro variables, fijamos una segunda comparación con la misma muestra y el mismo algoritmo. Se agregaron las participaciones de depósitos a plazo y en moneda extranjera conocidas al cierre t−2 y su variación en doce meses. La especificación y las dos ventanas de prueba se conservaron.

| Modelo con composición del depósito | Desarrollo 2016–18 | Prueba 2019–22 | Prueba 2023–26 |
|---|---:|---:|---:|
| Solo información bancaria | 42,30% | 58,51% | **32,42%** |
| Información bancaria y climática | 40,24% | 58,86% | **31,89%** |

**La mejora climática deja de repetirse.** En el primer bloque sumó 0,35 puntos y en el segundo restó 0,53 puntos. En 2023–26, las ubicaciones elegidas con clima alcanzaron S/789 000 menos de los descensos observados. El especialista tiene una explicación bancaria plausible para los movimientos y parte de esa información se puede medir públicamente. El saldo a plazo observado es un indicador parcial, pues los archivos abiertos no identifican las fechas de vencimiento. Como prueba para invertir en una solución climática, el resultado es desfavorable.

## Medición y controles

Los archivos mensuales de la SBS contienen saldos de cuentas de ahorro y a plazo agregados por oficina. Para cada mes y provincia medimos `máximo(depósitos al cierre anterior − depósitos al cierre actual, 0)`. Sumamos el resultado de las tres seleccionadas y lo dividimos por la suma de la misma medida en todas las candidatas del periodo. Una caída refleja la variación neta mensual. Renovaciones, transferencias, vencimientos, cambios de oficina y variaciones en el equivalente en soles de los saldos en moneda extranjera pueden intervenir. El indicador tampoco distingue depósitos de comerciantes ni mide retiros de efectivo, pérdidas económicas, mora o ahorros.

Para las decisiones se usan únicamente saldos y variables climáticas conocidos hasta el cierre t−2. La muestra comprende Amazonas, Áncash, Cajamarca, La Libertad, Lambayeque, Piura, San Martín y Tumbes. Exigimos saldo positivo de créditos registrado en una oficina provincial en septiembre del año anterior, 24 cierres positivos consecutivos de depósitos y el mismo número de oficinas en las doce últimas observaciones conocidas. La cantidad de candidatas por mes en la prueba fue de 35 a 39. Hay una sola muestra común y tres plazas en cada una de las políticas. Los umbrales y ventanas se fijaron por escrito antes de ejecutar la prueba. SHA-256 de `prueba.py` en ese momento `233e93b9f249eea592662d7032caffd34c2a48fa613ec7b8b2432f687f59246d`.

Se reentrena un modelo de árboles con los eneros a abriles de años anteriores. Las variables bancarias incluyen tamaño, volatilidad, tendencia mensual, cambios acumulados de tres y doce meses, promedio de descensos recientes, comportamiento de los mismos meses de los dos años anteriores, mes del año, departamento y oficinas conocidas. Se añade el mismo conjunto de señales climáticas históricas para comparar el mismo algoritmo con y sin ellas. Las once variables incluyen la estacionalidad local y regional de daños viales por lluvia, los conteos recientes de eventos en SINPAD y las anomalías de temperatura del mar. Las frecuencias de daños recientes quedan congeladas tras diciembre de 2023 por problemas de calidad de ese registro. Los retrasos y las fechas se describen en [la verificación de las fuentes de clima](../territorio/mtc/README.md).

La regla de mayor saldo ganó por poco el desarrollo de 2016–18, con 38,87% frente a 38,86% de la regla de volatilidad. Se conservó para los dos bloques futuros y se publicaron también las demás reglas. El hito de 2017 pertenece al desarrollo; el de 2023, a la prueba. Los años 2020 y 2021 incluyen los efectos de la pandemia y concentran grandes movimientos. La diferencia de los modelos fue cero en ambos.

De 1 202 combinaciones candidatas de provincia y mes en 2019–26, 1 198 tienen un par de saldos observado. En enero y febrero de 2025 las oficinas de Condorcanqui y Rodríguez de Mendoza dejaron de aparecer en el registro comparado. Se conservan como candidatas cuando se habría podido decidir con los datos conocidos; ninguna política las seleccionó. Sus saldos faltantes no se convirtieron en cero. El denominador usa los casos observables. Con los códigos exactos de las oficinas idénticos en t−2, t−1 y t, el incremento climático fue de 0,51 puntos. Al excluir 2020 fue 0,68, al excluir 2023 fue 0,57, al excluir ambos fue 0,79 y al quitar todas las observaciones de Trujillo fue 0,80 puntos. Las selecciones permanecen fijas en estas sensibilidades.

El intervalo descriptivo del 95% mediante 20 000 remuestreos pareados de campañas para la diferencia clima menos banca en la especificación inicial fue de +0,07 a +1,39 puntos. Hay ocho campañas y cinco tuvieron diferencia nula. Una prueba de signos bilateral sobre las tres con diferencia da 0,25. Con tan pocas campañas y variabilidad entre años, sería prematuro sostener que el clima añade valor de forma repetible. El análisis de una eventual acción de Tesorería tendría que incluir vencimientos reales, concentración de depositantes y traspasos.

## Reproducción

Desde esta carpeta, con pandas, NumPy, scikit-learn y threadpoolctl, ejecutar `python prueba.py` y `python auditoria.py`. El primero regenera `decisiones.csv` y `resultados.csv` y el segundo `por_campana.csv` y `sensibilidad.csv`. Las variables climáticas se toman de las carpetas hermanas `territorio/` y `territorio/mtc/`. Se incluye `saldos.csv.gz` con saldos provinciales mensuales y conteos de oficinas, y `cambios_oficinas.csv` con los meses donde cambió la composición en alguna de las tres fechas usadas en la sensibilidad.

Para la comparación financiera enriquecida ejecutar `python sensibilidad_composicion.py` desde la misma carpeta. `composicion.csv.gz` contiene las variables públicas agregadas. `decisiones_composicion.csv` y `resultados_composicion.csv` conservan sus selecciones y métricas.

Los saldos provienen de 177 archivos mensuales de la SBS correspondientes a enero de 2012 a septiembre de 2026. Cada enlace y huella SHA-256 está en [fuentes_sbs.csv](fuentes_sbs.csv). El equipo cotejó las fechas internas, los totales y la ausencia de duplicados por oficina y mes. Se normalizaron nombres de provincia y departamento y se sumaron los depósitos y el número de oficinas activas de CMAC Trujillo. Para usar una nueva extracción con `fecha,departamento,provincia,depositos_miles_soles,oficinas`, ejecutar `python prueba.py --sbs archivo.csv`. Para regenerar el cruce de composición, ejecutar `python auditoria.py --oficinas archivo_por_codigo_de_oficina.csv`. [Archivo oficial de ejemplo, SBS, septiembre de 2025](https://intranet2.sbs.gob.pe/estadistica/financiera/2025/Setiembre/C-1234-se2025.XLS).
