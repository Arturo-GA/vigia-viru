# ¿Dónde financiar tres verificaciones después de una crecida?

En Bolivia, la clasificación pública de radar identificó los tres recortes con mayor proporción de agua temporal en las etiquetas de referencia. En Paraguay, el clasificador entrenado eligió un recorte con agua etiquetada que el método público pasó por alto entre sus tres primeros. Estos resultados permiten discutir cuánto cuesta equivocarse antes de financiar verificaciones sobre el terreno.

| Evento y presupuesto de tres recortes | Radar público Otsu | Regla calibrada | Modelo entrenado | Mejor selección según las etiquetas |
|---|---:|---:|---:|---:|
| Bolivia, 15/02/2018, 15 recortes evaluables | 51,71 % | 49,85 % | 49,85 % | 51,71 % |
| Paraguay, 31/10/2018, 13 de 14 evaluables | 4,07 % | 4,97 % | 6,05 % | 8,39 % |

Cada cifra es el promedio, con igual peso por recorte elegido, del porcentaje de superficie etiquetada cuya imagen mostró agua fuera de los cuerpos de agua permanente. Las fechas corresponden a las adquisiciones de Sentinel-1. Las máscaras humanas interpretan imágenes de satélite. [Datos y metadatos de Sen1Floods11](https://github.com/cloudtostreet/Sen1Floods11)

### Dos decisiones que se pueden inspeccionar

- **Bolivia.** Ambas estrategias habrían enviado las dos primeras visitas a los recortes 129334 y 314919. Para la tercera, Otsu eligió el 432776, con agua en 69.982 de 153.234 píxeles etiquetados. El modelo eligió el 103757, con 35.298 de 88.013. Otsu incluyó 34.684 píxeles adicionales con agua confirmada por interpretación de las imágenes.
- **Paraguay.** La tercera visita de Otsu fue al recorte 40936. Tenía 215.331 píxeles etiquetados, todos secos, y 46.813 sin etiqueta. El modelo priorizó el recorte 1029191, con 12.700 píxeles de agua entre 213.957 etiquetados y 8.125 sin etiqueta. Los métodos coincidieron en las otras dos zonas. La regla calibrada también señaló el recorte 1029191, en segundo lugar. Un analista que revisara ambos métodos convencionales podría identificar esa misma zona. Los límites de posible afectación se superponen si se toma en cuenta toda la superficie sin etiqueta.
- Con uno o dos recortes permitidos, ambos métodos alcanzaron el mismo resultado dentro de cada país. Con cuatro, empataron en Bolivia y Otsu superó al modelo en Paraguay. Con cinco, empataron en Bolivia y el modelo superó a Otsu en Paraguay. El detalle de todas las decisiones está en [presupuestos.csv](presupuestos.csv).

### Diseño de la prueba

1. Usamos cuatro recortes del conjunto oficial de entrenamiento por cada uno de nueve eventos fuera de América Latina. Seleccionamos los recortes mediante un hash reproducible de su identificador. De los 36 elegidos, 35 contenían píxeles con etiqueta, radar y superficie fuera del agua permanente. Entrenamos con hasta 6.000 píxeles por recorte, 210.000 en total.
2. La referencia pública usa la capa Otsu incluida por los autores. Una segunda regla usa umbrales para las dos bandas de radar, elegidos buscando la mayor intersección sobre unión en el entrenamiento. Resultaron medias de 5 × 5 píxeles por debajo de −17 dB en VV y −21 dB en VH. La regresión logística regularizada usa ambas bandas, sus medias locales, la variación local de VH y dos interacciones. Seleccionamos el umbral de clasificación en el mismo conjunto de entrenamiento, antes de puntuar Bolivia y Paraguay.
3. En cada recorte se consideran los píxeles con radar válido, con clasificación Otsu disponible y fuera de la máscara pública de agua permanente de JRC. Esa cobertura común da a todos los métodos la misma superficie observable. La cola se ordena por la fracción de superficie que cada método identifica como agua. Las etiquetas humanas entran después, al evaluar qué encontró cada selección. En Paraguay hubo una abstención por cobertura común vacía. [Detalle de la abstención](abstenciones.csv)
4. Evaluamos 15 recortes del conjunto boliviano reservado. Usamos como evaluación secundaria los 14 paraguayos incluidos en el conjunto oficial de prueba, sin haber entrenado en recortes paraguayos de ningún conjunto. El presupuesto principal fue de tres visitas y la sensibilidad de una a cinco. La traza registra también los píxeles de intersección y unión, el centro geográfico de cada recorte y los límites inferior y superior de agua posible si la parte sin etiqueta estuviera seca o inundada. [Trazas por recorte](recortes.csv) · [Muestra completa](muestra.json)

### Qué decisión podría tomar la Caja

Con presupuesto para tres verificaciones, Riesgos podría comparar las zonas sugeridas con las que un analista priorizaría con todos los mapas oficiales disponibles a esa hora y la distribución de su cartera. El equipo de campo tendría que confirmar qué negocios sí estuvieron afectados, si deseaban asistencia y qué respuesta llegó a tiempo. En este ensayo cada visita tiene el mismo costo supuesto y cada zona pesa lo mismo. Un recorte puede abarcar campos, humedales o suelo deshabitado.

Se trata de una comparación geográfica retrospectiva entre eventos distintos, incluidos algunos de entrenamiento posteriores a 2018. La clasificación localiza agua después de que pasó el satélite. La prueba peruana requeriría recortes locales, contraste con fuentes de campo y un registro de cuándo estuvo disponible cada insumo. Los mapas ópticos de Sullana de 2017 y las imágenes de Catacaos de 2023 ofrecen referencias para ese ensayo. [Copernicus 2017](https://mapping.emergency.copernicus.eu/activations/EMSR199/) · [UNOSAT 2023](https://unosat.org/static/unosat_filesystem/3542/UNOSAT_A3_Portrait_EQ20230321PER_LambayequePiura_23MAR2023.pdf)

### Reproducir

Con Python, NumPy y rasterio instalados, ejecutar los dos comandos desde esta carpeta. Los 224 rásteres abiertos ocupan unos 106 MB y se descargan en la carpeta temporal que se indique. El resultado queda en tres CSV y un JSON junto al código.

```sh
python descargar.py carpeta-temporal
python evaluar.py carpeta-temporal
```

Fuente del diseño y los datos. Bonafilia, Tellman, Anderson e Issenberg (2020). [Publicación de Sen1Floods11](https://openaccess.thecvf.com/content_CVPRW_2020/html/w11/Bonafilia_Sen1Floods11_A_Georeferenced_Dataset_to_Train_and_Test_Deep_Learning_CVPRW_2020_paper.html)
