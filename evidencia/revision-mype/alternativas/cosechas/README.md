# ¿Qué calendarios de pago agrícolas merecen una revisión preventiva?

Simulamos que el equipo de Riesgos puede revisar tres cultivos por mes. El propósito sería comprobar por anticipado si cambia el flujo de caja esperado y si conviene conversar con las oficinas que los financian. La decisión, los cupos y el umbral son supuestos del experimento. Los volúmenes de cosecha y las temperaturas del Pacífico son observados.

**Resultado.** En los 84 meses de 2019–2025 hubo 108 caídas materiales entre 1.516 cultivos-mes elegibles. De las 252 revisiones posibles, la regresión con clima detectó 47 caídas y los árboles con clima detectaron 48. Quitar las variables del Niño a los árboles elevó el total a 52. La ventaja del dato climático para este uso sigue sin demostrarse.

| Capacidad mensual | Regresión con clima | Árboles con clima | Árboles sin clima |
|---|---:|---:|---:|
| Un cultivo | 19 | 23 | 23 |
| Tres cultivos | 47 | 48 | 52 |
| Cinco cultivos | 70 | 70 | 74 |

## Cómo se hizo la comparación

- Se usaron las 22 series agrícolas nacionales mensuales PN01777AM a PN01798AM de BCRPData, enero de 2007 a diciembre de 2025, en miles de toneladas. La fuente primaria es el Ministerio de Agricultura y el INEI. El contexto climático son las anomalías observadas Niño 1+2 y Niño 3.4 de NOAA.
- El resultado positivo es una cosecha mensual inferior al 80% de la mediana de ese mismo mes en los cinco años anteriores. Se examinan los cultivos con una referencia mínima de 5.000 toneladas y de al menos 10% de su percentil 95 de volumen reciente. Así una pequeña diferencia fuera de temporada no absorbe todas las revisiones.
- Al inicio del mes observado, la última cifra reciente de producción que permiten los dos métodos es la de tres meses atrás y las últimas temperaturas son las de dos meses atrás. La estacionalidad se calcula únicamente con años previos. Los archivos históricos descargados pueden contener revisiones posteriores de las cifras. Esta prueba no reconstruye cada publicación en su fecha original.
- Se calcularon señales de tendencia reciente y estacional, volatilidad y calendario. Se ensayaron una regresión logística regularizada con efectos de cultivo, interacciones por cultivo y clima, y árboles de decisión ensamblados que también pueden aprender relaciones no lineales. La selección de intensidad de regularización y complejidad se comparó en 2015–2018. Para los resultados de 2019–2025 se usaron la regresión climática con C = 0,02 y los árboles de cinco hojas. Cada año se reestimaron parámetros con observaciones previas a noviembre del año anterior. La capacidad principal fue fijada en tres revisiones al mes.
- Las dos listas de tres cultivos difirieron en 71 de 84 meses. Los árboles climáticos detectaron 14 caídas exclusivas y la regresión, 13. Las diferencias anuales en aciertos fueron +1, 0, −1, 0, −2, 0 y +3. Un remuestreo de los siete años completos produjo un intervalo descriptivo del 95% de −6 a +9 aciertos netos.

## Qué permitiría decidir a la Caja

La producción nacional puede diferir de la cosecha, el precio y la liquidez de los clientes de una agencia. Estos datos no contienen vencimientos, pagos, saldos, precios locales ni el efecto de intervenir. Harían falta exposición y resultados agregados por cultivo, agencia y mes para evaluar una modificación real de los calendarios. La prueba desaconseja presentar estos aciertos como beneficio económico o cambiar condiciones de crédito a una persona.

## Cómo reproducirlo

Con Python, `numpy`, `pandas`, `scikit-learn` y `threadpoolctl` instalados, ejecutar desde este directorio:

```console
python ensayo.py
python robustez.py
```

Se incluyen copias de los datos usados. El primer comando genera `predictions.csv` con la observación y las puntuaciones de cada cultivo elegible por mes. El segundo resume la cobertura y las discrepancias. `descargar.py` permite volver a obtener los datos de los publicadores. Los archivos suministrados conservan el corte del ensayo.

[Catálogo de series del BCRP](https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/produccion-agropecuaria-miles-de-toneladas) · [NOAA, índices del Pacífico](https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices)
