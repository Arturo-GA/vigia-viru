# Prueba externa con registros viales de 2024–2026

**En la red vial nacional de 2026, los árboles y la regla híbrida habrían enviado los tres cupos a las mismas provincias en los cuatro meses.** Acertaron en Cajamarca en febrero y marzo. Una regla que pondera el saldo por la frecuencia estacional de daños añadió Jaén en enero. El MTC documentó allí una restricción en la PE-02B. Este contraste tampoco justifica desarrollar el modelo de árboles para asignar inversiones.

## Diseño fijado antes de abrir los reportes

Cada primero de enero, febrero, marzo y abril de 2024, 2025 y 2026 se asignan tres cupos provinciales con el mismo presupuesto. Hay ocho departamentos en el universo territorial del estudio; cada provincia debe tener créditos registrados en una oficina de la Caja en septiembre del año anterior. El archivo `seleccion.csv` recoge las doce decisiones de cada una de las cuatro políticas, con sus tres prioridades. Se generó y se registró su huella digital antes de leer los desenlaces externos. SHA-256 de los bytes locales con finales CRLF `98047d9b7aa0a074cecaca9fa5044382a654d7136ea983457f637acb3a6323a6`.

Mantenemos los parámetros del árbol y de la regla híbrida de la primera prueba. Ajustamos el árbol una sola vez con las etiquetas mensuales de INDECI hasta noviembre de 2023 para respetar la demora de un mes al preparar enero de 2024. El modelo y la regla reciben las mismas características históricas. En cada decisión usamos información hasta el final del mes t−2 y los siguientes límites adicionales.

- Las etiquetas confiables de daños a carreteras, puentes y caminos terminan en diciembre de 2023. La estacionalidad usa los años que tienen datos válidos para esos meses. Las fórmulas de «daño reciente» y «último año» utilizan las últimas ventanas válidas, que quedan desactualizadas en 2025 y 2026. El rezago está explícito en `hasta_danos`. Los ceros no confiables de 2024 y 2025 quedan fuera.
- La ocurrencia de lluvias, inundaciones y huaicos en SINPAD sí proporciona registros hasta diciembre de 2025 en el extracto disponible. Para las decisiones de marzo y abril de 2026 usamos diciembre de 2025 como última fecha para esta característica. Las anomalías mensuales de NOAA tienen corte t−2, en una versión retrospectiva que puede incorporar revisiones.
- La regla híbrida multiplica el saldo por una mezcla de frecuencia estacional (55%), reciente (25%) y anual (20%). Comparamos también las selecciones que surgen del producto estacional × saldo y del saldo sin ponderación. El saldo corresponde a la oficina en la provincia y está expresado en miles de soles.

Los reportes de evaluación son de redes con coberturas diferentes. Los resultados de 2024–25 y 2026 se muestran por separado. Cada provincia con al menos un reporte elegible en un mes cuenta una vez, aunque una carretera haya sufrido varios eventos.

## Red nacional del MTC, enero–abril de 2026

El archivo oficial, con corte al 20 de agosto, contiene 1 362 emergencias desde enero de 2026. Retuvimos los eventos del cuatrimestre de evaluación cuya ruta nacional empieza por `PE`, cuyo estado inicial fue `INTERRUMPIDO` o `RESTRINGIDO` y cuya causa fue precipitación pluvial o cuyo evento fue huaico o inundación de plataforma. El cruce con el universo del estudio arrojó **216 reportes distintos en 66 combinaciones de provincia y mes**.

| Método | Enero, de 18 provincias documentadas | Febrero, de 19 | Marzo, de 20 | Abril, de 9 | Porcentaje del saldo registrado en las 66 ubicaciones mensuales alcanzado por la selección |
|---|---|---|---|---|---:|
| Árboles × saldo | Ninguna confirmada | Cajamarca | Cajamarca | Ninguna confirmada | 7,13% |
| Regla híbrida × saldo | Ninguna confirmada | Cajamarca | Cajamarca | Ninguna confirmada | 7,13% |
| Frecuencia estacional × saldo | Jaén | Cajamarca | Cajamarca | Ninguna confirmada | 9,50% |
| Solo saldo | Ninguna confirmada | Cajamarca | Cajamarca | Ninguna confirmada | 7,13% |

El 27 de enero el MTC registró erosión de plataforma por lluvias en la **PE-02B, distrito San José del Alto, provincia de Jaén**. Su estado inicial fue tránsito restringido, registro `VIALES-005276`. La política estacional había seleccionado Jaén, Trujillo y Chiclayo. Las otras tres habían incluido Cajamarca en lugar de Jaén. La prueba comprende una sola campaña y cuatro decisiones correlacionadas. Un episodio vial provincial no identifica las rutas de los negocios, la porción de cartera afectada ni el costo que la Caja hubiera evitado.

## Proyectos de Provías Descentralizado, enero–abril de 2024 y 2025

Usamos las emergencias de clase `EV` con tipos 2 o 6 (pérdida o erosión de plataforma) y 3 o 4 (desborde o huaico). La combinación de códigos permite comprobar daños viales, aun cuando la causa climática no se acredita en cada caso de erosión. Se empleó la fecha de ocurrencia del campo principal. El campo alternativo de fecha puede diferir un día. El panel de proyectos de esta capa administrativa **no representa todas las carreteras de cada provincia**.

- En 2024 aparecieron dos combinaciones de provincia y mes, Cutervo en enero y Tumbes en febrero. Ninguna estaba entre las tres prioridades de las cuatro políticas en esos meses.
- En 2025 aparecieron siete reportes en cinco combinaciones de provincia y mes, en Chota y Cutervo. Ninguna estaba entre las tres prioridades en su respectivo mes.

Estas ausencias de coincidencia no permiten contar falsas activaciones. Un evento fuera de los proyectos informados queda sin observar. Por este mismo motivo no agregamos estos resultados al denominador de la red nacional.

## Reproducción y fuentes

Desde esta carpeta, con los paquetes de la prueba territorial instalados, ejecutar `python congelar.py` y después `python evaluar.py`. `insumos.csv` contiene las variables disponibles en cada decisión y basta para regenerar las selecciones a partir del panel de entrenamiento en la carpeta superior. `reportes.csv` contiene los campos públicos utilizados, con número de reporte o identificador, ruta y fecha. `decision_verificada.csv` registra selecciones y coincidencias. El SHA-256 del archivo MTC original es `ac5af965cdb10bc74ec3633c76a22c3128db6b1ea15933c673815a5f385bd84e`.

`preparar.py` regenera `insumos.csv` aceptando, en orden, los archivos normalizados de eventos 2003–20 y 2021–25, saldos SBS de septiembre por oficina y TXT de temperaturas NOAA. Las instrucciones de obtención están en [la metodología territorial](../README.md). Para reconstruir `reportes.csv`, `evaluar.py --provias cruce_vial.csv --nacional mtc.csv` acepta el extracto de clase EV con `id,ocurrencia,dep,prov,dist,ruta,tipo,causa` y el CSV original nacional en Windows-1252. Para el extracto EV usar `OBJECTID`, `FECHA_OCURRENCIA` como fecha UTC, los nombres del dominio oficial de `DEPARTAMENTO` y `TIPO`, y las columnas `PROVINCIA`, `DISTRITO` y `COD_RUTA`. Los filtros de año, mes, territorio y oficina quedan en el código.

Los registros nacionales proceden del catálogo público del MTC, bajo licencia Open Data Commons Attribution. [Ficha y licencia del MTC](https://www.datosabiertos.gob.pe/dataset/emergencias-en-la-red-vial-nacional-ministerio-de-transportes-y-comunicaciones-%E2%80%93-mtc) · [CSV original del MTC](https://www.datosabiertos.gob.pe/sites/default/files/3.%20Reporte%20Emergencias%2001.01%20al%2020.08.2026%20COES-MTC.csv). Los registros de proyectos y el diccionario de campos proceden de [Provías Descentralizado, capa oficial](https://gis.proviasdes.gob.pe/server/rest/services/Emergencias_Viales_1/MapServer/0).
