# ¿Dos estaciones anticipan las crecidas del río Chicama?

El comité quería saber si un modelo podía señalar a tiempo cuándo valdría la pena revisar la exposición comercial aguas abajo. Para probar primero la señal física, simulamos las decisiones diarias que se habrían tomado al cierre del día. Para cada método contamos los episodios que empezó a anticipar entre dos y tres fechas después y cuántas alertas falsas generó.

La regla que vigila el último aforo de Salinar detectó 5 de 12 comienzos de crecida y produjo 22 falsos avisos. El modelo de árboles detectó 4 de 12 y produjo 25 falsos avisos. Con esta prueba, **no recomendamos a la Caja invertir en desarrollar ese modelo de alertas**. La muestra de crecidas es pequeña. Conocer el costo por verificación y el valor de un día de anticipación podría servir para evaluar otras políticas.

## Qué medimos

Elegimos el tramo antes de calcular los resultados. CAMELS-PE identifica El Tambo (−7.574, −78.707, 684 m) como estación inmediatamente aguas arriba de Salinar (−7.662, −78.961, 343 m) en la cuenca Chicama. Entre 1998 y 2025 hay 8 650 días con aforo observado en ambas. El extracto conserva los huecos y usa el caudal diario observado expresado como lámina de escorrentía en mm/día.

Para esta prueba una crecida empieza cuando el caudal observado en Salinar supera **2,8375 mm/día**, tras al menos tres días consecutivos con caudal igual o inferior. Ese límite es el percentil 95 de las observaciones de entrenamiento. Su equivalencia con un desborde, con un umbral oficial de peligro o con daños a un mercado requeriría evidencia local.

Entrenamos hasta 2013 y calibramos entre 2014 y 2017. Dejamos fuera del desarrollo los bloques 2018–2021 y 2022–2025. En cada decisión usamos únicamente el día disponible y sus rezagos. Los modelos con dos estaciones usan el caudal reciente, su tendencia de un día, la media semanal y la época del año. La regresión lineal regularizada predice el máximo caudal de la ventana futura. Los análogos históricos, la regresión logística y los árboles predicen si se inicia un episodio. La regla de persistencia utiliza el último caudal de Salinar. La hora de publicación de los aforos históricos se desconoce, por lo que repetimos la prueba suponiendo un día de retraso.

Todos disponen de hasta ocho revisiones por año y de una revisión como máximo cada cuatro días. Se buscó el umbral de cada método que anticipara más crecidas durante la calibración, con un máximo de doce falsas en esos cuatro años. Los empates se resolvieron por menos falsas y luego menos avisos sin etiqueta. La regla de persistencia ganó esa calibración con dos aciertos. Cada método decide si gasta el cupo disponible. Los presupuestos máximos son iguales y el uso real se muestra en la tabla. Si los datos faltan, no se emite una alarma. Si el último dato disponible en Salinar ya excede el umbral, tampoco se emite una alarma de inicio. Cada episodio se cuenta una vez. Las fechas de emisión de cada bloque terminan el 28 de diciembre para mantener las etiquetas futuras dentro del bloque.

## Resultados fuera de entrenamiento y calibración

Para inicios a uno o dos días, seis pares de estaciones de cuatro cuencas del centro y sur permitieron una comprobación externa en 2018–2025. Con aforos del día, el modelo lineal de dos estaciones anticipó 29 de 99 casos estación–episodio y emitió 104 falsas alarmas. El último aforo anticipó 22 con 106 falsas y una regla de nivel y tendencia anticipó 36 con 136 falsas. Dos pares comparten estación de destino. [Resultados externos](validacion_cuencas.csv)

Con un día de retraso, el modelo lineal y el último aforo anticiparon 14 de 99, con 136 y 115 falsas alarmas respectivamente. Los 17 pares del norte carecían de antecedentes conjuntos suficientes en 1998–2013. [Cobertura de las estaciones](cobertura_cuencas.csv) · [Avisos fechados](avisos_cuencas.csv)

| Método | Aciertos / 3 crecidas de 2018–21 | Aciertos / 9 de 2022–25 | Revisiones totales | Falsas totales |
|---|---:|---:|---:|---:|
| Último aforo de Salinar | 0 | 5 | 27 | 22 |
| Caudal proyectado con regresión lineal | 0 | 0 | 2 | 2 |
| Análogos con dos estaciones | 1 | 2 | 12 | 9 |
| Regresión logística con dos estaciones | 0 | 0 | 3 | 3 |
| Árboles con dos estaciones (*gradient boosting*) | 1 | 3 | 29 | 25 |

El 6 de marzo de 2021 los árboles habrían anticipado la crecida del 9 de marzo. La regla de persistencia no la anticipó. El 25 de marzo de 2025 la regla sí habría anticipado la crecida del 28 y los árboles la dejaron pasar. Los árboles identificaron dos episodios que la regla omitió y la regla identificó tres que los árboles omitieron. Comparar los dos bloques evita presentar un ejemplo favorable como ventaja general.

**Sensibilidad.** Al introducir un día de retraso en los aforos, los árboles calibrados con el mismo presupuesto pasaron a cero avisos para la ventana de dos a tres días. La persistencia anticipó siete crecidas y produjo veinte falsas. Para una ventana más corta de uno a dos días, con los datos del día disponibles, la regresión lineal con ambos aforos anticipó seis crecidas con diecisiete falsas, la persistencia cuatro con veintiuna y los árboles tres con veintiocho. Esta ventana secundaria sugiere una hipótesis sencilla para una nueva prueba en otras estaciones y campañas. Para una medida que exige dos días de ejecución, una alerta emitida la víspera puede llegar tarde.

## Alcance de la decisión bancaria

La comparación usa dos estaciones y doce episodios fuera del desarrollo. El archivo es retrospectivo e incorpora los controles de calidad de su publicación. Queda por comprobar qué datos tenía una agencia el día de cada decisión, qué avisos oficiales de SENAMHI o SONICS recibió, qué comercios estaban expuestos y qué acción podía ejecutar con la anticipación disponible. El experimento no mide mora, pérdidas evitadas ni comerciantes beneficiados.

## ¿Conviene abrir revisiones adicionales?

Tras observar los resultados anteriores, probamos una hipótesis **exploratoria**. Cada día, la Caja podría abrir una revisión si lo indica la regla de Salinar o el método complementario. Reconstruimos ambos indicadores diarios antes de aplicar un único cupo de ocho revisiones al año y un único intervalo de cuatro días entre avisos. Conservar los umbrales anteriores permite comprobar qué decisiones adicionales habría tomado la Caja sin consultar etiquetas futuras. El límite de doce falsas en calibración sirve para juzgar también la combinación. La unión de árboles lo incumple con diecisiete.

| Política diaria | Aciertos / 3 en 2018–21 | Aciertos / 9 en 2022–25 | Revisiones fuera de calibración | Falsas fuera de calibración |
|---|---:|---:|---:|---:|
| Salinar | 0 | 5 | 27 | 22 |
| Salinar con umbral más bajo | 0 | 5 | 29 | 24 |
| Salinar o árboles | 0 | 6 | 42 | 36 |
| Salinar o análogos | 0 | 6 | 31 | 25 |
| Salinar o proyección lineal | 0 | 5 | 27 | 22 |
| Salinar o logística | 0 | 5 | 27 | 22 |

Para la regla más permisiva consideramos cada umbral observado en 2014–17 que añadía al menos una señal diaria. Se eligió el que más episodios anticipaba sin sobrepasar el presupuesto de falsas. En empate se optó por aprovechar más revisiones y después por el umbral más estricto. El umbral pasó de 2,366 a 2,311 mm/día. Sumar señales puede desplazar otras, como ocurrió el 5 de marzo de 2021. Ese día, la política combinada con árboles emitió una falsa y el intervalo de cuatro días impidió emitir la señal del 6 que, por sí sola, habría anticipado la crecida del 9.

Los dos métodos complementarios anticiparon seis episodios, cinco compartidos con Salinar. El sexto de los árboles fue el 27 de febrero de 2025. El 24 de febrero **ambas señales estaban activas**. La regla sola había gastado una revisión el día 23 y la combinación tenía el día 24 disponible. Este acierto se explica por el calendario de las revisiones. El sexto de los análogos fue el 7 de abril de 2023, señalado por el método de análogos el 5. Si el último aforo disponible corresponde al día anterior, Salinar sola, con árboles y con análogos anticipan los mismos siete episodios. Sus falsas son veinte, veinte y treinta y una respectivamente.

Si cada revisión cuesta *C* y cada episodio adicional anticipado aporta el mismo beneficio bruto *V*, en esta muestra los árboles exigen **V > 15 × C** frente a Salinar sola. Los análogos exigen **V > 4 × C**. Habría que sumar a cada umbral sus costos de puesta en marcha y operación. No medimos cuánto valía actuar en cada fecha, los gastos concretos de la Caja ni la eficacia de una acción. Estos resultados tampoco constituyen una validación independiente de la hipótesis complementaria, que surgió después de revisar el primer ensayo.

## Reproducción

`aforos.csv.gz` contiene exclusivamente las columnas `flow_obs` de las dos estaciones de CAMELS-PE v1.0.1 desde el 1 de enero de 1998. `tambo` identifica `PE_47E0A2A8` y `salinar` identifica `PE_211001`. Los valores vacíos indican observaciones faltantes. Con Python y los paquetes NumPy, pandas, scikit-learn y threadpoolctl, ejecutar desde esta carpeta lo siguiente.

```sh
python prueba.py
```

`resultados.csv` registra la calibración, las dos pruebas, sus umbrales y los conteos. `avisos.csv` registra método, fecha de emisión, resultado y comienzo observado de cada episodio anticipado. Para regenerar también el extracto desde la descarga de los autores, ejecutar lo siguiente.

```sh
python prueba.py --archivo-camels CAMELS-PE_v1.0.1.zip
```

Para regenerar el ensayo complementario, ejecutar `python revision_adicional.py` después de `prueba.py`. `revision_resultados.csv` contiene los conteos y `revision_avisos.csv` explicita qué señal activó cada revisión y su desenlace.

SHA-256 del ZIP utilizado `17545b4834b44c974eeab3444e039e1c1aff00a2594b311a8ac19a1f256b0ac0`.

Datos derivados de CAMELS-PE v1.0.1, de H. Llauca, C. Montesinos-Caceres, M. Gutierrez-Reynaga y W. Lavado-Casimiro (2026). La muestra se distribuye bajo CC BY 4.0. [Dataset en Zenodo](https://zenodo.org/records/21195425) · [Descripción de los autores](https://essd.copernicus.org/preprints/essd-2026-386/) · [Licencia](https://creativecommons.org/licenses/by/4.0/).
