# Mapa de los mercados de Virú y Chiclayo

La vista inicial reúne dos recuadros independientes, uno por ciudad. Cada recuadro tiene su propia escala en metros. En una pantalla angosta se muestran uno debajo del otro. Tocar el punto naranja o su nombre acerca el mercado. En esa vista, cada punto verde abre la ficha de un negocio simulado. El control de la cabecera permite volver a la comparación.

El banco compararía fondos preventivos entre dos territorios. La cercanía entre el Modelo de Chiclayo y José Balta, unos 790 m en línea recta, permite estudiar si podrían compartir transporte o espacio. Esa posibilidad requiere confirmar accesos y capacidad en campo. Los colores del suelo, las vías y los edificios provienen de cartografía de referencia. Estimar el riesgo de inundación requiere información hidráulica específica.

## Qué representan los tres mercados

| ID | Mercado y dirección censada | Latitud | Longitud | Puestos operativos / fijos en 2016 | Clientes simulados |
|---|---|---:|---:|---:|---:|
| las | Luis Alberto Sánchez, Av. 3 de Diciembre s/n, Virú | −8.423611 | −78.779287 | 107 / 107 | 15 |
| modelo | Modelo de Chiclayo, calle Arica s/n, Chiclayo | −6.765947 | −79.839083 | 910 / 910 | 8 |
| balta | Mercado de Abastos José Balta, Av. Nicolás de Piérola s/n, Chiclayo | −6.763977 | −79.832181 | 524 / 524 | 7 |

El INEI registró puestos en 2016. Un comerciante puede ocupar varios y la ocupación puede haber cambiado. La cartera de 30 clientes es un escenario creado para la demostración. Sus coordenadas se generan alrededor del mercado y se mantienen separadas de los conteos censales. [INEI, Virú, p. 103](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=103) · [INEI, Chiclayo, p. 107](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf#page=107)

Los pines de Chiclayo corresponden al centro geométrico de los polígonos de cada mercado en OpenStreetMap. José Balta está en Nicolás de Piérola y el Modelo colinda con Arica. Las fichas de OSM permiten comprobar el nombre y el contorno de cada uno. [Modelo de Chiclayo](https://www.openstreetmap.org/way/201959200) · [Mercado de Abastos José Balta](https://www.openstreetmap.org/way/518138554) · [Municipalidad Provincial de Chiclayo, acceso del Mercado Modelo por Arica](https://www.gob.pe/institucion/munichiclayo/noticias/876587-cambian-sentido-de-via-en-calle-arica-cuadra-6)

El pin de Luis Alberto Sánchez usa las coordenadas del registro histórico 1943, frente al puente. El centro del polígono cartografiado como «Mercado de Puente Virú» está aproximadamente a 30 m de ese punto. Una visita sirve para ubicar el acceso útil para el traslado de mercadería. [Listado de mercados con coordenadas](https://es.scribd.com/document/475755276/Listado-3-xlsx) · [Polígono cartográfico](https://www.openstreetmap.org/way/1427223696)

## Cartografía y atribución

El archivo `dist/cartografia.js` conserva geometrías locales en longitud y latitud WGS84. Cada geometría identifica el recuadro en `properties.region`. Los dos recortes de teselas vectoriales OpenFreeMap corresponden a la edición `20261115_080022_pt` y el nivel 13. Se consultaron el 21 de noviembre de 2026. También se descargaron de OpenStreetMap las tres huellas de mercado. El identificador y la versión de cada polígono figuran en `properties.way` y `properties.version`. [Servicio de teselas](https://tiles.openfreemap.org/planet) · [Capas de OpenMapTiles](https://openmaptiles.org/schema/)

| Región | Oeste | Sur | Este | Norte |
|---|---:|---:|---:|---:|
| viru | −78.797 | −8.438 | −78.761 | −8.410 |
| chiclayo | −79.853 | −6.778 | −79.818 | −6.752 |

El atributo `properties.kind` distingue `road` (vía principal), `street` (calle o camino), `water` (agua o cauce), `field` (zona agrícola), `town` (área urbanizada) y `market` (huella de mercado). La escala gráfica se calcula para el recuadro visible.

La atribución visible del mapa es **© OpenStreetMap contributors · OpenFreeMap · © OpenMapTiles**. Los datos de OpenStreetMap y el extracto vectorial derivado se distribuyen bajo ODbL 1.0. [Créditos de OpenStreetMap](https://www.openstreetmap.org/copyright) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) · [Atribución de OpenFreeMap](https://openfreemap.org/quick_start/)

## Reproducir la extracción

La aplicación abre el archivo local sin solicitar mapas a terceros. Para regenerar los datos cartográficos desde la raíz del repositorio, usar Python y una conexión a Internet.

```sh
python -m pip install mapbox-vector-tile==2.2.0 shapely==2.2.0
python demo_viru/preparar_cartografia.py --cache RUTA_TEMPORAL
```

El script recorta las teselas y las áreas de estudio, une segmentos de la misma clase y simplifica la geometría. Conserva cinco decimales para el dibujo. La carpeta de caché conserva los originales para repetir la extracción sin conexión. Al regenerar sin caché se descarga la versión entonces vigente de cada contorno de mercado.
