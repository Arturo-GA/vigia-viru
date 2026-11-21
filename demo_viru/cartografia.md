# Mapa del corredor de Virú y Chao

El fondo de la demo contiene una copia local de calles, carreteras, cursos de agua, áreas urbanizadas y campos agrícolas. Funciona sin consultas externas. Los puntos que representan negocios afiliados son simulados. El fondo sirve para reconocer el entorno. Confirmar que un puesto se inundaría requiere datos de amenaza y una verificación local.

## Qué representa cada punto de mercado

Las coordenadas señalan el entorno del mercado, en grados decimales WGS84. Una visita debe confirmar el ingreso, la cota del puesto y el acceso al depósito. Las cifras de puestos corresponden al censo de 2016. Un mismo comerciante puede ocupar varios puestos. La afiliación a Caja Trujillo y la participación en una intervención se medirían por separado. [Directorio Nacional de Mercados de Abastos del INEI, p. 103 del PDF](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=103)

| Mercado | Referencia del INEI | Latitud | Longitud | Puestos en funcionamiento / fijos en 2016 | Comprobación del punto |
|---|---|---:|---:|---:|---|
| Luis Alberto Sánchez | Av. 3 de Diciembre s/n, Virú | −8.423611 | −78.779287 | 107 / 107 | El registro histórico lo sitúa frente al puente. En OSM un polígono rotulado «Mercado de Puente Virú» está a unos 30 m del punto. [Polígono](https://www.openstreetmap.org/way/1427223696) |
| Modelo de Virú | Av. Miguel Grau 295, Virú | −8.413970 | −78.753465 | 130 / 130 | El polígono «Mercado Modelo» de OSM se encuentra a unos 40 m del punto histórico. [Polígono](https://www.openstreetmap.org/way/1544082657) |
| Central de Chao | Av. César Vallejo s/n, Chao | −8.540577 | −78.677622 | 180 / 193 | El punto de OSM lleva el nombre «Mercado Central de Chao». [Nodo](https://www.openstreetmap.org/node/4384058301) |

Los dos pines de Virú reproducen las coordenadas de los registros 1943 y 1942 en la copia consultable del listado. El MINSA publicó el padrón de la Meta 6 basado en el CENAMA. [Copia del listado con coordenadas](https://es.scribd.com/document/475755276/Listado-3-xlsx) · [Publicación oficial del MINSA](https://www.gob.pe/institucion/minsa/informes-publicaciones/1517673-lista-de-mercados-cenama-y-municipalidades-de-la-meta-6-del-programa-de-incentivos-a-la-mejora-de-la-gestion-municipal-2021)

## Datos y atribución

El archivo `dist/cartografia.js` conserva el orden longitud, latitud de GeoJSON. La ventana cubre desde −78.85 hasta −78.62 de longitud y desde −8.57 hasta −8.37 de latitud. La extracción usa 30 teselas del nivel 13 de OpenFreeMap, edición `20261115_080022_pt`, consultada el 21 de noviembre de 2026. Cada camino corresponde al detalle disponible en esa edición. [Servicio vectorial](https://tiles.openfreemap.org/planet) · [Esquema de capas OpenMapTiles](https://openmaptiles.org/schema/)

| Valor de `properties.kind` | Geometría | Contenido |
|---|---|---|
| `road` | LineString | Carreteras y vías principales, con su clase en `properties.class` |
| `street` | LineString | Calles locales, vías de servicio y caminos |
| `water` | LineString o Polygon | Ríos, canales, acequias y superficies de agua. El atributo `name` figura cuando aparece en la fuente |
| `field` | Polygon | Áreas cartografiadas como agrícolas |
| `town` | Polygon | Uso residencial, industrial y comercial |

En toda vista del mapa se debe mantener visible la atribución **© OpenStreetMap contributors · OpenFreeMap · © OpenMapTiles**. Los datos de OpenStreetMap y el extracto vectorial derivado se distribuyen bajo ODbL 1.0. OpenFreeMap distribuye las teselas con el esquema OpenMapTiles. [Créditos y licencia de OpenStreetMap](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) · [Ejemplo de atribución de OpenFreeMap](https://openfreemap.org/quick_start/)

## Cómo reproducir la extracción

El navegador lee el archivo incluido directamente. Para regenerarlo, desde la raíz del repositorio y en un entorno Python con acceso a Internet, ejecutar lo siguiente.

```sh
python -m pip install mapbox-vector-tile==2.2.0 shapely==2.2.0
python demo_viru/preparar_cartografia.py
```

El script recorta cada tesela y luego toda la ventana, une segmentos contiguos de la misma clase, simplifica su trazado y conserva cinco decimales. La opción `--cache RUTA` permite guardar los originales para repetir el proceso sin conexión. La fecha del juego de teselas queda fijada en el script. Las magnitudes de pérdida y la exposición de cada mercado se calculan en el escenario financiero de la demo.
