# Expedientes de inversión territorial y comprobación independiente

Caso de investigación, noviembre de 2026. El objetivo fue elegir cada primer día de enero a abril tres provincias con agencia para preparar continuidad ante incidencias viales. Cada plaza tiene el mismo costo supuesto. Una política que ordena por probabilidad de daños multiplicada por saldo de oficinas de la provincia maximiza un indicador de exposición. La medida concreta financiada y su eficacia no están validadas por esta prueba.

## Qué estaba disponible al decidir

Se agregaron por provincia los créditos registrados en las oficinas de Caja Trujillo en septiembre del año anterior. Se utilizaron el calendario, los registros de lluvia intensa, inundación y huaico, los campos de daño a caminos, carreteras o puentes, y las anomalías mensuales de temperatura del mar. La fecha más reciente de las series de eventos y temperaturas es el final del mes t−2. Los archivos son retrospectivos y revisables. No se dispuso de los cortes operativos originales tal como se publicaron día a día. La versión retrospectiva de NOAA tiene una climatología oficial revisable. Se comparan decisiones reproducibles bajo el supuesto de disponibilidad con un mes de margen.

En 2012–2015 se evaluaron cinco reglas y dos modelos. Se escogió *gradient boosting* y la regla que ordena por saldo × mezcla de frecuencia provincial estacional, reciente y anual. Coeficientes de la regla: 55%, 25% y 20% respectivamente. La selección y condiciones se congelaron al evaluar 2016–20 y luego se consiguió el conjunto de años 2021–25. En la segunda fuente, los seis campos de daños a infraestructura vial están a cero en toda la nación en 2024 y 2025, por lo que la prueba principal termina en 2023. Ocho departamentos candidatos según saldos previos: Amazonas, Áncash, Cajamarca, La Libertad, Lambayeque, Piura, San Martín y Tumbes.

| Campaña enero–abril | Saldo en provincias afectadas alcanzado por tres plazas, regla | Modelo | Número de aciertos regla / modelo |
|---|---:|---:|---:|
| 2016 | 41,96 % | 43,41 % | 4 / 5 |
| 2017 | 50,34 % | 48,55 % | 9 / 8 |
| 2018 | 36,04 % | 36,04 % | 3 / 3 |
| 2019 | 63,26 % | 63,26 % | 5 / 5 |
| 2020 | 0,00 % | 0,00 % | 0 / 0 |
| 2021 | 10,60 % | 15,72 % | 1 / 2 |
| 2022 | 8,12 % | 24,47 % | 1 / 4 |
| 2023 | 43,53 % | 43,53 % | 8 / 8 |

El saldo del numerador representa las oficinas de las provincias seleccionadas con al menos un registro de daño vial ese mes. El denominador corresponde a todas las provincias candidatas con daño vial registrado. Un mismo saldo puede figurar en varios meses. Ninguna de esas sumas representa soles salvados, pérdidas del banco ni mora individual.

En 2016–2020 hubo 21 aciertos para cada método, 48,11% de ese saldo territorial con el modelo y 48,66% con la regla. En los 12 meses de 2021–2023, 14/36 elecciones tuvieron incidencia vial con el modelo y 10/36 con la regla, 35,40% y 31,55% del indicador. Hubo cinco cambios de lista, de los que cuatro añadieron acierto y uno tuvo saldo observado idéntico. El mejor de los otros cuatro comparadores en 2021–2023, aunque no fue el elegido en validación, tuvo 12/36 y 33,89%.

Para el periodo total 2016–2023 el modelo cubrió 41,47% frente a 39,72%. Seis de 32 meses favorecieron al modelo, dos favorecieron la regla y 24 empataron. Un intervalo orientativo por remuestreo pareado de las ocho campañas con 50.000 repeticiones es −0,60 a +6,78 puntos porcentuales. Sin 2022, la mejora conjunta cae a +0,20 puntos. En 2021–2023, remuestrear solo tres campañas da 0 a +16,34 puntos; muestra muy pequeña. No acredita superioridad estable. La cobertura distrital más estricta que exige daño en el mismo distrito donde se registra el saldo dio 37,01% vs 39,87% en 2016–20, y 23,12% vs 19,05% en 2021–23, con cuatro aciertos de la regla y seis del modelo en este segundo periodo.

## Tres decisiones y un caso adverso

| Fecha de la decisión | Regla de cartera e historial | Modelo | Resultado de los registros públicos |
|---|---|---|---|
| 1 de marzo de 2022 | Trujillo, Chiclayo, Cajamarca | Trujillo, Cajamarca, Jaén | Ambos acertaron Cajamarca. El modelo también acertó Jaén. El 3 de marzo en el distrito de Jaén se registró daño a carretera y un puente destruido. En la misma provincia había una oficina en ese distrito con S/57,05 millones registrados en septiembre de 2021. [Registro 149729](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0/query?where=IDE_SINPAD%3D149729&outFields=IDE_SINPAD%2CFECHA%2CPROVINCIA%2CDISTRITO%2CSPUENTE_DESTRU%2CSCARRE_AFECTA&returnGeometry=false&f=pjson) |
| 1 de abril de 2022 | Trujillo, Cajamarca, Chiclayo | Cajamarca, Trujillo, Chota | El modelo acertó Chota y la regla no registró aciertos en los tres elegidos. En el distrito de Chota consta daño vial el mismo 1 de abril; por sí solo no respalda anticipación de un despliegue físico. También hubo daños a caminos rurales el 11 y 18 de abril en Tacabamba, misma provincia. El saldo de la oficina en el distrito de Chota en septiembre de 2021 fue S/37,94 millones. [Registros 151845, 152651 y 152802](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0/query?where=IDE_SINPAD%20IN%20%28151845%2C152651%2C152802%29&outFields=IDE_SINPAD%2CFECHA%2CPROVINCIA%2CDISTRITO%2CSCARRE_AFECTA%2CSCAMIRURAL_DESTRU&returnGeometry=false&f=pjson) |
| 1 de marzo de 2023 | Trujillo, Chiclayo, Cajamarca | Trujillo, Cajamarca, Chiclayo | Misma selección. Los tres registraron afectación. En Chiclayo hubo daños a carretera en el distrito de Chiclayo el día 9 y en José Leonardo Ortiz el día 10. Ambos tenían oficinas. La IA no cambió la inversión aun con una emergencia grave. [Registros 166400 y 166587](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0/query?where=IDE_SINPAD%20IN%20%28166400%2C166587%29&outFields=IDE_SINPAD%2CFECHA%2CPROVINCIA%2CDISTRITO%2CSCARRE_AFECTA&returnGeometry=false&f=pjson) |
| 1 de febrero de 2017 | Trujillo, Chiclayo, Jaén | Chiclayo, Trujillo, Chachapoyas | La regla acertó en las tres provincias, el modelo en dos. En Pucará, provincia de Jaén, hubo inundación el día 2 y lluvia intensa el día 23 con daños viales (SINPAD 82202 y 82328). [Base histórica de INDECI](https://portal.indeci.gob.pe/direccion-politicas-y-planes/base-de-datos-de-emergencia-y-danos/base-de-datos-de-emergencia-y-danos-2003-2020/) |

La ganancia provincial en febrero de 2022 merece cautela adicional. Las fichas de Asunción (149369) y Encañada (149413) documentan daño en la provincia Cajamarca. Ninguna de las dos localidades tenía una oficina propia en la tabla de septiembre del año anterior. [Consulta de ambos registros](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0/query?where=IDE_SINPAD%20IN%20%28149369%2C149413%29&outFields=IDE_SINPAD%2CFECHA%2CPROVINCIA%2CDISTRITO%2CSPUENTE_AFECTA%2CSCARRE_AFECTA&returnGeometry=false&f=pjson)

Una revisión bancaria con los boletines contemporáneos puede superar esta regla. El desborde del río en Lajas (Chota) el 24 de marzo de 2022 había sido precedido por un aviso de SENAMHI. El boletín del 27 de marzo incluyó a Chota, Jaén y Cajamarca. Los datos dan fundamento a la selección retrospectiva de abril y también muestran por qué un profesional podía llegar a ella por otros medios. [INDECI sobre Lajas](https://www.gob.pe/institucion/indeci/noticias/594824-cajamarca-utoridadeslocales-) · [COEN, 27 de marzo](https://portal.indeci.gob.pe/wp-content/uploads/2022/03/BOLET%C3%8DN-INFORMATIVO-MONITOREO-DE-PELIGROS-Y-PERSPECTIVAS-N086-27-03-2022.pdf)

## Una decisión alternativa de Tesorería

Se probó cuánto reservar al principio de cada mes si se hubiese comprometido una plaza contingente de igual tamaño en cada provincia con saldo y el compromiso se activara al registrarse un incidente vial durante el mes. Se estimó la distribución mensual del número total de provincias afectadas. La dependencia geográfica entre eventos ya figura en la respuesta observada. Esta es una simulación de compromisos, sin clientes o disposiciones efectivas de dinero. Se eligieron los métodos según su desempeño en 2012–2015, antes de los dos bloques de evaluación. La regla elegida fue un cuantil histórico estacional con corrección según el cambio de los tres últimos meses observables. El modelo elegido fue un conjunto de árboles de regresión cuantílica. El costo de insuficiencia se ponderó nueve veces el costo de exceso en el objetivo principal del percentil 90, y cuatro veces en el percentil 80. Son proporciones hipotéticas de costos.

| Costo medio de error por mes, menor es mejor | Regla 2016–2020 | IA 2016–2020 | Regla 2021–2023 | IA 2021–2023 |
|---|---:|---:|---:|---:|
| Percentil 90 | 1,915 | 2,375 | 2,867 | 3,450 |
| Percentil 80 | 2,310 | 2,880 | 3,433 | 3,917 |

En el percentil 90, la reserva de la IA bastó en 23/32 meses y la regla en 28/32. Se descartó usar ese modelo para dimensionar una bolsa de liquidez. Para repetir, ejecutar tesoreria.py y consultar tesoreria_decisiones.csv.

## Repetir las pruebas

El [panel de entrada](panel_territorial.csv.gz) contiene una fila por provincia y mes, incluidos los meses sin incidente registrado. Son series agregadas y reproducibles a partir de fuentes públicas. El panel contiene los inputs reconstruidos desde 2007 con historia desde 2003. Las trazas documentan la validación 2012–2015 y la prueba enero–abril de 2016–2023. Cada fila de la [traza territorial](decisiones_territoriales.csv) indica fecha, método, saldo territorial seleccionado, aciertos, provincias elegidas, provincias con daño dentro de las elegidas y saldo total de las provincias con daño. La columna `realizado` representa un techo construido con los resultados observados, reservado para evaluar.

Con Python 3, numpy, pandas 2.2 y scikit-learn 1.6.1, ejecutar desde esta carpeta:

```sh
python modelo.py
python resumen.py
python tesoreria.py
```

modelo.py vuelve a ajustar las políticas y regenera la traza territorial. resumen.py calcula los intervalos con remuestreo pareado por campaña. tesoreria.py ajusta los modelos de cuantiles y regenera [sus decisiones](tesoreria_decisiones.csv). La [auditoría distrital](auditoria_distrital.csv) conserva la segunda lectura que solo suma el saldo de oficinas situadas en el distrito que reportó daños. Los campos de saldo están expresados en **miles de soles de la oficina**, no del lugar donde se encuentra la mercadería.

### Cómo reconstruir los datos de entrada

1. Descargar el [archivo validado del INDECI 2003–2020](https://portal.indeci.gob.pe/wp-content/uploads/2021/10/BD-EMER-Y-DA%C3%91OS-INTEGRADA-2003-2020-validada.xlsx). Su SHA-256 es `4083141e13702f42de5d638dd49f9516028c23b6dc6a300671c883d220ee6b0a`. En la hoja “BD 2003-2020”, la fila 3 contiene los nombres. Para 2021–23 consultar el [visor de emergencias](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0) por año con paginación, fecha del evento, departamento, provincia, distrito, peligro y los seis campos de daños de camino rural, carretera y puente (afectado y destruido). En 2021–23 se descargaron 11.756, 11.336 y 15.861 registros totales, antes de filtrar por peligro y territorio. Hay 1.211, 935 y 2.150 filas con algún daño vial positivo, respectivamente.
2. Unificar nombres sin tildes, las variantes de huaico y las categorías de inundación y lluvia. Para cada provincia y mes contar cuántos eventos de esos tres tipos existen y si al menos uno informa algún valor vial positivo. La etiqueta cero significa “sin un reporte coincidente en esta edición”. No identifica ausencia física de daño. El visor cambió su registro en 2024. La auditoría de los seis campos del país dio cero positivos en las 22.515 filas de 2024 y las 28.161 de 2025. Estos años se excluyeron del panel vial.
3. En los [XLS mensuales de SBS](https://intranet2.sbs.gob.pe/estadistica/financiera/2021/Setiembre/C-1234-se2021.XLS) filtrar CMAC TRUJILLO, sumar los créditos directos totales de septiembre previo por provincia y asignar saldo cero donde no registra oficina. Los enlaces por año y las huellas figuran en [el inventario](fuentes_sbs.csv). Para la auditoría distrital, conservar el distrito de cada oficina y contar cada saldo una sola vez ese mes aunque existan varios eventos en ese distrito.
4. Unir [los índices mensuales de NOAA](https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices), columnas de anomalía Niño 1+2 y Niño 3.4. Para el mes evaluado t, usar el mes t−2. En el panel `e1` es log(1 + eventos en t−2), `e3` es el mismo cálculo con los últimos tres meses admitidos, y `sst1` y `sst34` son las dos anomalías.
5. El script [reconstruir_panel.py](reconstruir_panel.py) contiene las fórmulas exactas de todas las variables, incluido el alisado de las frecuencias. Acepta cuatro archivos normalizados: eventos históricos y su extensión (date, dep, prov, dist, tipo, road), saldos SBS (anio, departamento, provincia, creditos_miles_soles) y el TXT de NOAA. Ejemplo: `python reconstruir_panel.py eventos.csv eventos_extension.csv sbs_agencias_sept.csv sst.txt`. Conservar los nombres de provincia y departamento normalizados; las ciudades elegibles cada campaña son únicamente aquellas con saldo positivo.
