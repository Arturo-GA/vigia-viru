# ¿Se puede anticipar una crecida en Puente Ñácara con mayor precisión?

**Para decidir si comprometer dinero, esta prueba es inconclusa.** En el río Piura, a la altura de Chulucanas, corregir el pronóstico horario del SENAMHI con una regresión redujo el error promedio. Pero el mayor caudal verificado en la muestra reservada para prueba fue 575,8 m³/s. Ningún valor alcanzó los cortes de 690 o 1.100 m³/s que usamos para examinar crecidas. Con estos registros no se puede medir cuántas decisiones preventivas acertaría la Caja ni cuánto capital necesitarían sus clientes.

## Un pronóstico que el analista sí tenía

El 13 de marzo de 2023, durante el ciclón Yaku, SENAMHI estimó 1.095,3 m³/s para el día 15 a las 14:00, con un rango de 995,5 a 1.195. El PDF se creó 44,2 horas antes de esa hora. El boletín del 16 registró 354,7 m³/s para ese mismo instante. En la mañana del **14**, a las 07:00, el aviso oficial registró 1.110,69 m³/s y umbral rojo. Para evaluar una decisión importa el momento exacto en que el comerciante habría tenido que actuar. [Pronóstico del 13](https://www.senamhi.gob.pe/load/file/03525SENA-40.pdf) · [Observación publicada el 16](https://www.senamhi.gob.pe/load/file/03525SENA-43.pdf) · [Aviso del 14](https://www.senamhi.gob.pe/?ca=25675&ce=47E0522C&p=avisos-detalle-hidrologicos)

## Cómo se hizo el contraste

- Descargamos 170 PDF históricos del producto de pronóstico **horario** de la estación Puente Ñácara del SENAMHI. En 158 se identificaron cinco lecturas recientes y diez pronósticos con su rango. Los 12 restantes se excluyeron como emisores. Cada lectura observada legible y anterior a la creación de su boletín pudo servir para verificar pronósticos anteriores. SENAMHI identifica el producto como de emisión durante avenida. [Catálogo de pronósticos](https://www.senamhi.gob.pe/?p=pronostico-caudales)
- Convertimos las fechas de creación con zona horaria a hora peruana. Las tablas sin fecha o zona quedan excluidas. Usamos la creación del PDF como aproximación de disponibilidad porque el sitio carece de un historial de la hora exacta de publicación. Solo comparamos valores **instantáneos** de la misma estación y hora, con una anticipación de 18 a 72 horas desde la creación y el respaldo de otro boletín posterior. No se imputaron huecos de observación.
- Ajustamos una sola regresión regularizada con 375 pares en 2022–2023. Usa el pronóstico oficial, cinco resúmenes del caudal ya observado, la hora objetivo y la anticipación en horas. Tanto el objetivo como su verificación debían estar disponibles antes de 2024 para integrar el entrenamiento. Ningún dato posterior se usa para construir las variables de una emisión.
- En 2024–2025 verificamos 220 pares de 56 emisiones. La anticipación efectiva fue de 18,14 a 53,74 horas. Hubo 170 instantes distintos, con emisiones sucesivas que en algunos casos pronosticaban la misma hora. Repetimos el análisis conservando solo la última emisión elegible por instante. El muestreo de verificaciones depende de que haya un boletín posterior con esa lectura y no representa la serie continua.

| Método | Error absoluto medio, 220 pares | Error absoluto medio, 170 instantes únicos |
|---|---:|---:|
| Pronóstico oficial | 26,5 m³/s | 28,0 m³/s |
| Repetir el último caudal | 26,0 m³/s | 26,5 m³/s |
| Promediar el oficial y el último caudal | 25,0 m³/s | 25,9 m³/s |
| Regresión regularizada | 22,8 m³/s | 24,4 m³/s |

En 2025 por separado, sobre 40 pares, la regla que promedia el pronóstico y la última lectura de la misma hora obtuvo un error de 64,2 m³/s frente a 69,1 de la regresión. El umbral rojo que figura en avisos de 2023 es 1.100 m³/s. En otro informe técnico SENAMHI publica 690 para naranja y 1.151 para rojo. Mantenemos esos dos cortes de análisis (690 y 1.100) visibles para que no se interpreten como niveles oficiales constantes durante toda la serie. [Aviso de marzo de 2023](https://portal.indeci.gob.pe/emergencias/boletin-informativo-de-aviso-hidrologico-n1261-2023-del-24-03-2023/) · [Informe técnico del SENAMHI](https://www.senamhi.gob.pe/load/file/01403SENA-38.pdf)

## Reproducción

`pares.csv` contiene origen, objetivo, plazo, identificadores de los dos boletines, lecturas resumidas y verificación. `fuentes.csv` registra las URL, huellas SHA-256, fechas y estado de extracción. `resultados.csv` incluye resultados por año, método y unidad de análisis.

Desde esta carpeta, con Python y NumPy, `python verificar.py` vuelve a calcular los resultados desde los pares. Para regenerar las trazas desde los documentos públicos también hace falta `pypdf`. Ejecutar `python verificar.py --pdfs RUTA_DE_CACHE --descargar`, indicando una carpeta fuera del repositorio. Los SHA-256 permiten comprobar si SENAMHI reemplazó algún boletín. Esta prueba cubre únicamente los pronósticos horarios históricos de Puente Ñácara que aparecen en la tabla de fuentes.
