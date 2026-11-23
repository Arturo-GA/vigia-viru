# ¿En qué cuenca reservar una inspección preventiva por escasez de agua?

**La regla de caudal y lluvia eligió una cuenca que efectivamente entró en déficit en cuatro de 27 decisiones evaluables. La regresión logística lo hizo en dos.** Para esta decisión, los resultados favorecen continuar con la regla. Esta prueba histórica se ejecutó el 22 de noviembre de 2026.

## La decisión de la Caja

El primer día de marzo, junio, septiembre y diciembre se reserva una sola visita a una asociación agrícola para revisar acceso a almacenamiento, turnos de riego y contratos de agua. Se busca anticipar un periodo en el que los caudales medios de dos meses consecutivos caigan por debajo del percentil 20 histórico de cada mes y estación. Por ejemplo, el primero de septiembre se elige con información hasta julio y se observa qué ocurrió en octubre y noviembre. El supuesto de capacidad es una visita de igual coste en cada zona. El gasto real, la pérdida crediticia evitada y la eficacia de una visita requieren evidencia de campo y bancaria.

Se eligieron por cobertura de datos seis cuencas del norte antes de calcular resultados. Las estaciones de análisis fueron El Tigre (Tumbes), El Ciruelo (Chira), Raca Rumi (Chancay-Lambayeque), Yonán (Jequetepeque), Salinar (Chicama) y Condorcerro (Santa). Una estación representa las condiciones del río en su punto de control. La entrega de agua a las parcelas también depende de los embalses, derechos, derivaciones y la operación de canales.

## Resultado fuera de muestra

| Método | 2014–2019, 19 visitas | 2020–2025, 8 visitas | Total, 27 visitas |
|---|---:|---:|---:|
| Frecuencia histórica de déficit por estación y calendario | 1 | 0 | 1 |
| Último nivel de caudal relativo a su mes | 2 | 2 | 4 |
| Índice de caudal y lluvia, regla elegida en desarrollo | 2 | 2 | 4 |
| Doce periodos históricos análogos | 1 | 1 | 2 |
| Regresión logística, modelo elegido en desarrollo | 1 | 1 | 2 |
| Árboles de gradiente | 2 | 1 | 3 |
| Turnos con algún déficit observado en las cuencas elegibles | 7 | 2 | 9 |

La regla logró un acierto exclusivo en dos turnos, diciembre de 2014 en Jequetepeque y diciembre de 2020 en Chira. En ambos, el modelo eligió Chicama. Los otros 25 turnos tuvieron el mismo desenlace para las dos estrategias. En los 19 turnos en que las seis cuencas estuvieron disponibles a la vez, la regla acertó tres veces y la regresión una.

El 1 de septiembre de 2024, la regla eligió Chira y el modelo Chicama. Ambas cuencas registraron déficits. El caudal de octubre y noviembre de Chira alcanzó respectivamente el 30,1 % y el 8,8 % del umbral local correspondiente. En Chicama alcanzó el 52,8 % y el 10,1 %. La ANA documentó posteriormente la caída de caudal de los ríos Chira y Piura. MIDAGRI estimó más de S/82 millones en pérdidas y afectaciones agropecuarias en toda Piura entre agosto y octubre. La asociación entre esos daños y alguna visita de la Caja sigue por establecer. [Resolución y comunicado de ANA](https://www.gob.pe/institucion/ana/noticias/1050646-ana-declara-veda-de-aguas-superficiales-provenientes-de-las-unidades-hidrograficas-de-chira-y-piura). [Nota técnica 025 de MIDAGRI](https://cdn.www.gob.pe/uploads/document/file/7254063/5063792-nota-tecnica-n-025-analisis-del-impacto-de-las-sequias-en-el-sector-agropecuario-en-piura.pdf?v=1732196279).

## Cómo se probó

1. La normalización por estación y mes utiliza exclusivamente 1981–1995. Se requieren al menos ocho años válidos en la referencia. Un mes de río o lluvia entra al panel si cubre al menos 85 % de días. Las medias de índices de 3 y 6 meses exigen al menos 2 y 4 meses válidos, respectivamente.
2. Los predictores incluyen rango histórico del caudal, rango histórico de precipitación media de cuenca, agregaciones de 1, 3 y 6 meses y anomalías oceánicas Niño 1+2 y Niño 3.4. Todos terminan en el mes t−2. Los modelos incluyen identidad de cuenca y calendario. Los análogos usan las mismas ocho variables numéricas en la misma cuenca con una tolerancia de dos meses en la estación del año.
3. El entrenamiento empieza en 1996 y se actualiza una vez por año. El último caso de entrenamiento puede originarse en septiembre del año anterior, con desenlace hasta noviembre. El periodo de desarrollo 2006–2013 selecciona una regla y un modelo por número de aciertos y desempata por intensidad del déficit. La regla asigna pesos 50 %, 30 % y 20 % al último rango de caudal, su media trimestral y la media trimestral de lluvia. Se comparan los dos ganadores en 2014–2019 y 2020–2025. El ambiente geográfico e histórico de ambas pruebas es compartido.
4. En cada fecha la competencia incluye todas las cuencas con predictores disponibles entonces. Solo se puntúan fechas con al menos tres cuencas y dos meses de desenlace observados en todas las candidatas. De 48 turnos de prueba, 27 satisfacen esta condición. El archivo contiene también decisiones con desenlaces desconocidos. El último turno, diciembre de 2025, queda fuera al requerir medición en 2026.
5. Las bases se publicaron retrospectivamente y pueden contener revisiones. El rezago de dos meses evita usar valores posteriores a la decisión, aunque la reproducción exacta de una emisión histórica requeriría las versiones disponibles entonces. Las reglas son reproducibles y comparables, y no representan el juicio de un comité humano consultado. La severidad se expresa sobre el umbral del río. Carecemos de saldos de clientes, costos de inspección y medidas posteriores para traducirla a soles. Si todas las visitas costaran C, cada estrategia gastaría 27 × C en los turnos evaluados.

## Reproducción y fuentes

Desde esta carpeta ejecutar `python prueba.py --panel`. El panel mensual incluido tiene 1 880 filas cuenca-mes y permite recalcular las decisiones sin descargar fuentes. Para reconstruir el panel desde registros diarios, colocar el ZIP CAMELS-PE v1.0.1 en la carpeta superior, el TXT de NOAA en `../prueba_clima/sst.txt`, y ejecutar `python prueba.py`. Se comprobó que ambos procedimientos generan idéntico SHA-256 para el archivo de decisiones. Se usaron pandas 3.0.6, NumPy 2.5.3 y scikit-learn 1.9.1.

- `panel_mensual.csv` contiene las variables observadas o derivadas por cuenca y mes de decisión. `q1/q3/q6` y `p1/p3/p6` son rangos de caudal y precipitación del último mes, tres y seis meses. `n12/n34` son anomalías en °C. `ratio1/ratio2` son caudal observado dividido por el umbral mensual en cada uno de los dos meses de desenlace. `hit` identifica los dos meses seguidos bajo umbral. `severity` mide el déficit proporcional medio frente al umbral cuando ocurre el evento.
- `cuencas.csv` recoge predicciones trimestrales por cuenca y `decisiones.csv` identifica la elección de cada método y su desenlace. `resultados.csv` resume todos los métodos. `resultados_seis.csv` restringe la evaluación a turnos con seis cuencas y `resultados_tres_o_mas.csv` incluye los de tres o más.
- Caudal observado y precipitación espacialmente agregada, CAMELS-PE v1.0.1 de Llauca et al. (2026). SHA-256 del ZIP `17545B4834B44C974EEAB3444E039E1C1AFF00A2594B311A8AC19A1F256B0AC0`. [Datos](https://doi.org/10.5281/zenodo.21195425). [Métodos de los autores](https://essd.copernicus.org/preprints/essd-2026-386/).
- Anomalías oceánicas mensuales de NOAA CPC, copia local con observaciones hasta octubre de 2026, recortadas por la fecha de cada decisión. SHA-256 `C7993D1E051D182D1F55F7F937E5B74B3BBD20E08DA5CBFC74BC5351A050A6C0`. [Archivo de NOAA](https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices).
