# ¿Reservar recursos el 10 de febrero en Piura?

**Resultado.** Un modelo público reducido asignó la probabilidad más baja de ocho temporadas precisamente a 2023, la única que superó el umbral físico. Con los datos que reconstruimos, usarlo para disparar una inversión única en febrero habría dejado escapar el caso que se quería detectar.

## La decisión que se ensayó

Cada 10 de febrero la Caja decidiría si reserva recursos para la temporada febrero–abril. La etiqueta es estrictamente hidrológica, la media de las tres descargas mensuales del río Piura en Puente Sánchez Cerro superior a 263,8333 m³/s. Ese umbral es el percentil 80 de 36 temporadas de 1982 a 2017 observadas en el archivo de los autores del estudio de Keating et al. (2021). La primera decena de febrero forma parte de la temporada objetivo. Los predictores se cortaron el 31 de enero y no incluyen observaciones de febrero. La decisión no tiene tres meses completos de adelanto y la media trimestral puede ocultar una crecida corta.

| Año | Caudal observado FMA (m³/s) | Probabilidad del modelo reducido | Anomalía de enero Niño 1+2 (°C) |
|---|---:|---:|---:|
| 2018 | 13,63 | 12,9 % | −0,74 |
| 2019 | 100,80 | 21,9 % | +0,80 |
| 2020 | 3,53 | 13,6 % | −0,03 |
| 2021 | 60,33 | 22,9 % | −0,74 |
| 2022 | 28,77 | 34,4 % | −0,70 |
| **2023** | **425,13** | **12,0 %** | **−0,24** |
| 2024 | 54,47 | 18,5 % | +0,83 |
| 2025 | 141,71 | 15,8 % | −0,20 |

## Comparadores

- La climatología da siempre 20 %, incidencia en los 35 años de entrenamiento (1983–2017). Las entradas de finales de 1981 para la primera temporada de 1982 faltaban en la serie mensual NOAA utilizada. El corte físico sí se calculó con las 36 temporadas originales.
- La regla costera activa ante una anomalía Niño 1+2 de enero mayor o igual a +0,5 °C. Acertó cero temporadas extremas y activó dos falsas alarmas, en 2019 y 2024.
- Una segunda regla agrega una señal de río: caudal de enero por encima de su percentil 80 histórico disponible y superior al diciembre previo. Con los registros recuperados, también activa en 2018, otra falsa alarma. Si falta caudal suficiente, conserva la regla costera. En 2025 no se pudo completar el dato mensual de enero de este control al cerrar el ensayo, por lo que se consultó únicamente la condición costera. En 2019, la condición costera sola ya activaba. En 2020 enero fue cero.
- La regresión logística con regularización compara la anomalía de enero en las regiones Niño 1+2 y 3.4, el cambio de la primera desde diciembre y la precipitación antecedente media de la cuenca en noviembre–diciembre. Su umbral principal de activación fue 75 %, el utilizado por el protocolo estudiado por Keating et al. Nunca lo alcanzó, al igual que la climatología. Al 50 % la decisión tampoco cambia. Al 25 % aparece una falsa alarma en 2022. La puntuación de Brier fue 0,136 frente a 0,115 de la climatología, donde menos es mejor. La única temporada positiva fue la última de las ocho en la clasificación del modelo.

El modelo se entrenó una sola vez hasta 2017, sin ajustar parámetros en 2018–2025. El experimento retrospectivo emplea la versión actual de los datos históricos. Las fechas exactas de publicación y revisiones de las series oceanográficas y de precipitación en cada año no están documentadas en la extracción. Para el caudal mensual se usan estadísticas verificadas después de los hechos. El modelo aprendido no usa esos caudales como predictor. El segmento de CAMELS-PE con caudal diario observado tiene lagunas. Completamos los resultados con las series mensuales independientes de la misma estación.

## Por qué no reproduce la mejora del artículo

El estudio original empleó estacionalidad condicionada a ENSO, temperatura de superficies oceánicas, caudales y precipitación incluida una predicción dinámica, según la fase. También comparó el sistema GloFAS v2. No se obtuvieron nuevas predicciones de esos modelos para 2018–2025. En su figura 7 histórica, entre 1982 y 2017, el sistema local habría registrado 5 aciertos, 2 falsas activaciones, 2 omisiones y 27 negativos correctos; GloFAS habría registrado 3, 0, 4 y 29. Se verificaron los siete eventos de la figura con los promedios observados del CSV público. Solo se clasificaron como activaciones los círculos de tono intenso del umbral oficial de 75 %. Los originales probabilísticos completos de GloFAS figuran en una ruta privada en el código de los autores.

Si cada activación cuesta C y cada activación acertada aporta un beneficio bruto B comparable, la mejora del período original valdría 2B − 4C. El beneficio bruto por acierto tendría que exceder 2C. No hay datos sobre el coste de una reserva real de la Caja, su capacidad de intervención, créditos protegidos o pérdidas evitadas. Los ocho años nuevos y su único evento extremo tampoco permiten concluir sobre todos los modelos y regiones.

## Verificación

Con Python 3.12 y las dependencias de `requirements.txt`, ejecutar `python verificar.py` desde la carpeta del informe. Se recalculan los caudales de prueba desde las tres mensualidades, el umbral físico desde los 36 años del artículo, las probabilidades desde las entradas del panel y las matrices contra hechos reales. `temporadas.csv` contiene las lecturas mensuales y su fuente. `predicciones.csv` conserva el resultado de cada año y umbral. El archivo de entrada `panel.csv` contiene tanto formación como evaluación. El estudio es computable sin conexión a internet.

## Fuentes

- Keating, Lee, Bazo y Block (2021), métodos y fechas de emisión; figura 7. https://nhess.copernicus.org/articles/21/2215/2021/nhess-21-2215-2021.html y https://nhess.copernicus.org/articles/21/2215/2021/nhess-21-2215-2021-f07.png
- Serie estacional histórica, columna data y años del archivo de los autores. Commit fe61d96dcf005510fa5ac11a14916c966ec06b32. https://gitlab.com/ckeating/peru_streamflow_prediction/-/blob/fe61d96dcf005510fa5ac11a14916c966ec06b32/data/piura_sf_3phasemei_1982-2017_bins_revised_timeseries_CV.csv
- CAMELS-PE v1.0.1, H. Llauca, C. Montesinos-Caceres, M. Gutierrez-Reynaga y W. Lavado-Casimiro, CC BY 4.0. Cuenca PE_201201, precipitación y caudal observado de meses previos. https://doi.org/10.5281/zenodo.21195425 . Anomalías mensuales oceánicas NOAA CPC. https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices
- INEI, Compendio Estadístico Piura 2021, cuadro 2.22 (2018), con mediciones del Proyecto Especial Chira-Piura. https://cdn.www.gob.pe/uploads/document/file/3958603/PIURA_COMPENDIO_ESTADISTICO2021_INEI.pdf
- SENAMHI, boletines hidrometeorológicos mensuales de Piura para febrero, marzo y abril de 2019. https://www.senamhi.gob.pe/load/file/03501SENA-87.pdf, https://www.senamhi.gob.pe/load/file/03501SENA-88.pdf y https://www.senamhi.gob.pe/load/file/03501SENA-89.pdf
- INEI, compendios de Piura, cuadro 2.22, mediciones del PECHP para 2020–2021 y 2023–2024. https://siar.regionpiura.gob.pe/documentos/estadisticas/phppESYxt.PDF y https://siar.regionpiura.gob.pe/documentos/estadisticas/phpdwzU7G.PDF
- ANA, Compendio Nacional de Estadísticas de Recursos Hídricos 2022, cuadro 1.3, promedios de Puente Sánchez Cerro. https://hdl.handle.net/20.500.12543/5651
- ENFEN, informes 04, 06 y 07 de 2025. En cada caso se tomó la columna del mes completo anterior al informe. https://cdn.www.gob.pe/uploads/document/file/7781204/6571653-informe-tecnico-enfen-marzo-2025.pdf , https://enfen.imarpe.gob.pe/download/informe-tecnico-enfen-ano-11-n06-al-16-de-abril-de-2025/?wpdmdl=1932 y https://repositorio.imarpe.gob.pe/server/api/core/bitstreams/395c91cb-d87a-49db-a993-59cb23facf5c/content
