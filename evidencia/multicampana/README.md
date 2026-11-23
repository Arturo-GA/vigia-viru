# ¿Mejora el clima regional la selección de créditos en tres campañas peruanas?

Se reconstruyeron tres temporadas enero–marzo (2021, 2022 y 2023) con microcréditos y créditos a pequeñas empresas de la institución peruana anonimizada FMOD. Las fechas definen cohortes de financiamiento. El archivo no permite clasificar a sus integrantes como damnificados ni separar prestatarios por distrito. Los campos de propiedad o tipo de vivienda tampoco identifican distritos de actividad. El diciembre previo y otros meses del año anterior sirven solamente para entrenar o construir señales.

## Comparación a igual capital

Las tres campañas suman 15.357 operaciones y 139 casos con más de 90 días de atraso en los primeros 180 días. Con el tope de S/200.000 por día, cada método colocó S/45.252.495 en total. La tabla mide el **monto original** de los préstamos que luego superaron ese umbral. Los importes más bajos indican menos capital originado asociado a mora grave. Se desconoce la pérdida definitiva.

| Enero a marzo | Puntaje original de la entidad | Convencional sin clima | Convencional con clima | Árboles sin clima | Árboles con clima |
|---|---:|---:|---:|---:|---:|
| 2021 | S/41.492,15 | S/40.929,38 | S/80.225,82 | S/47.185,57 | S/26.116,88 |
| 2022 | S/26.604,90 | S/50.386,69 | S/36.352,08 | S/68.787,71 | S/59.943,25 |
| 2023 | S/78.646,76 | S/74.095,05 | S/65.179,34 | S/113.550,42 | S/117.539,65 |
| **Tres campañas** | **S/146.743,81** | **S/165.411,12** | **S/181.757,24** | **S/229.523,70** | **S/203.599,78** |

En 2021, los árboles con clima obtuvieron la menor exposición de los cinco métodos. En 2022 ganó el puntaje de originación y en 2023 la regresión con clima. A S/100.000 por día, el método convencional sin clima obtuvo la menor exposición conjunta (S/65.538,94). A S/400.000 también la obtuvo (S/319.876,56). Los tres presupuestos se ensayan sobre los mismos créditos. En la primera temporada solo hubo 15 atrasos graves en el entrenamiento. El resultado permite descartar una promesa de superioridad estable con esta evidencia.

El comité simulado escoge cada día créditos completos ya aprobados históricamente. Cada método coloca la misma suma al céntimo. Se elige el máximo total factible bajo topes diarios de S/100 mil, S/200 mil y S/400 mil. Los costos de evaluar una cantidad diferente de expedientes quedan fuera. El desenlace principal es el importe original de préstamos con más de 90 días de atraso en algún cierre mensual durante los primeros 180 días. También se siguen los mismos créditos a más de 30 y 120 días. Los extractos publicados no identifican el capital finalmente cobrado, los castigos recuperados o la pérdida causada por el clima. Elegir otra cartera en esta simulación tampoco mide el efecto de denegarle crédito a un negocio.

Comparamos cinco políticas en cada temporada.

- El puntaje de originación que figura en los datos. Su dirección de riesgo se aprende con los datos históricos.
- Una evaluación convencional por regresión logística que incorpora monto, tasa, los puntajes de originación y de sobreendeudamiento, la categoría del crédito, el producto y la oficina codificados. Se incluye el mes del año mediante dos componentes periódicos. Excluimos el campo de plazo real porque el diccionario no aclara si su valor estaba fijado al desembolso. Es una referencia de análisis profesional. No participó un comité humano.
- El mismo método convencional con anomalías de temperatura del mar en Niño 1+2 y Niño 3.4 y la lluvia de seis cuencas del norte, con rezago de dos meses. Puede combinar clima con monto y puntaje.
- Árboles de gradiente con los predictores convencionales.
- Árboles de gradiente con esos mismos predictores y las mismas señales de clima.

Todos los créditos de un día reciben el mismo clima regional. Solo puede cambiar su orden cuando el modelo interpreta esa señal de manera distinta según características del crédito. Una corrección uniforme y creciente del puntaje original conserva exactamente su orden dentro de cada día. El ensayo no contesta si un aviso específico en el distrito del negocio habría cambiado la selección.

## Qué datos se usaron

**La pregunta distrital de Caja Trujillo queda abierta.** El código de oficina de FMOD carece de una correspondencia documentada con el distrito del negocio. El [catálogo de PRODUCE](https://www.datosabiertos.gob.pe/dataset/acceso-de-las-mipyme-al-cr%C3%A9dito-en-el-sistema-financiero-formal-ministerio-de-la-produccion) sí publica ubicación de la empresa y saldo, y su ficha carece de puntaje previo, entidad y pagos. SENAMHI publica [lluvia diaria grillada](https://www.gob.pe/institucion/senamhi/noticias/1398654-piscop-v3-0-la-nueva-referencia-de-datos-de-precipitacion-para-la-gestion-hidrica-y-el-monitoreo-climatico-en-el-peru). La dificultad está en enlazar el lugar de actividad con las decisiones y los cobros históricos de la misma entidad. En un [estudio de investigadores de la SBS](https://www.sbs.gob.pe/Portals/0/jer/DDT_ANO2023/DT%2002%20-%202024%20V2.pdf#page=15), el panel de comercio incluyó 1.115 distritos, entre enero de 2001 y junio de 2023. La lluvia extrema local se asoció con más impagos usando un modelo estadístico convencional. Esta evidencia territorial y nuestra comparación de políticas responden a preguntas distintas.

Se incluyeron las operaciones sin apoyo estatal de los segmentos microempresa y pequeña empresa. Se excluyeron como predictores el saldo, la fecha de cancelación, los atrasos futuros y las etiquetas retrospectivas de crisis del artículo. Para cada campaña se reentrenaron los mismos modelos con parámetros fijos y créditos desde enero de 2020 con al menos 180 días de seguimiento cumplidos antes del 1 de enero de la campaña. Los modelos y topes se fijaron antes de calcular los resultados multicampaña. No se separan independientes los cambios de política crediticia, la pandemia ni las causas de la mora. Las señales de clima se reconstruyeron con las series históricas revisadas.

Los datos provienen del [estudio peruano de Noriega y colaboradores](https://www.mdpi.com/2306-5729/10/5/63) y de su [archivo de créditos y diccionario](https://zenodo.org/records/14890903). Para el clima se usaron [NOAA](https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices) y [CAMELS-PE](https://doi.org/10.5281/zenodo.21195425). El [protocolo previo](../comite-yaku/README.md) documenta las reglas de mora, el ajuste de operaciones al tope y la relación entre este ejercicio y la decisión del comité de Caja Trujillo.

## Reproducción

`python probar.py RUTA/Data011.zip` desde esta carpeta. El script requiere pandas, NumPy, scikit-learn y threadpoolctl. El archivo debe coincidir con el SHA-256 publicado en el protocolo anterior. Los resultados incluyen [cohortes y tamaño del entrenamiento](cohortes.csv), [resultados de las cinco políticas](resultados.csv) y [totales por semana](semanas.csv). Los campos terminados en `_cent` son céntimos de sol; `tope` está en soles por día. Las tres políticas que incluyen o pueden reflejar condiciones del mercado son comparadores individuales, sin combinar presupuestos entre campañas.
