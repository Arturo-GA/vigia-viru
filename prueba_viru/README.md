# Virú | ¿Mejora la ruta las primeras diez llamadas?

**Decisión.** Construir la lista es viable. Con los supuestos ensayados, la información de ruta aporta poco frente a preguntar cuántos días de inventario quedan. La mejora no llega a la meta propuesta para la hackathon. El siguiente gasto que se justifica es contrastar algunos despachos reales con asesores, antes de invertir en IA o integrar más satélites.

## Resultado principal

Al fijar el corte al 14/03/2017, los tres métodos cuentan con el mismo aviso regional y diez llamadas. Un contacto es útil si el negocio se quedaría sin existencias esperando su entrega del 19 de marzo y el contacto oportuno podría evitar ese faltante. Son dos desenlaces potenciales **simulados** para cada negocio. Un negocio expuesto también puede recibir su pedido por otra vía, o carecer de una alternativa viable incluso después de una llamada.

| Prioridad | Útiles de 10 en la cohorte inicial | Casos útiles omitidos | Promedio por 10 en otras 2.000 cohortes |
|---|---:|---:|---:|
| A. Alerta por distrito | 1 | 3 | 0,87 |
| B. Alerta más inventario | 3 | 1 | 1,50 |
| C. Alerta más inventario y ruta | 2 | 2 | 1,80 |

En la cohorte inicial había cuatro faltantes evitables entre 30 comercios. C reemplazó tres nombres de B. Por ejemplo, V20 tenía cero días de reserva y su pedido local sufrió una demora de fondo de un día. Pasó del puesto 6 al 12. V12 cruzaba el puente pero su suministro consiguió llegar a tiempo; pasó del 11 al 5. Con cien órdenes de desempate alternativos sobre los mismos treinta, B siempre recuperó tres casos y C recuperó entre uno y tres.

En las 2.000 cohortes centrales, el aporte medio C menos B fue de **0,3055 negocios por diez llamadas**. C superó a B en 34,15 %, empató en 55,65 % y rindió peor en 10,20 %. La meta previa de dos negocios adicionales se alcanzó en 6,55 %. Las réplicas usan cohortes y desenlaces generados con los mismos supuestos. Estos porcentajes describen el simulador.

| Cambio aislado en los supuestos | Ganancia media de C sobre B por diez llamadas |
|---|---:|
| Sin cierre del puente, con demoras ordinarias | −0,14 |
| Un día de demora adicional por el cruce | −0,10 |
| Tres días, escenario central | +0,31 |
| Cinco días | +0,05 |
| Desvío o reposición espontánea disponible en 70 % | +0,05 |
| Ruta declarada perfectamente | +0,51 |
| Error de ruta en 50 % de las declaraciones conocidas | −0,05 |
| Rutas declaradas barajadas entre negocios | −0,03 |

Que cinco días produzcan menos beneficio que tres tiene una explicación concreta: el contacto solo puede adelantar el abastecimiento hasta tres días en este simulador. Una interrupción muy larga puede dejar al asesor sin una acción suficiente aunque identifique bien al negocio.

## Datos reales y alcance

- **Lluvia.** Se descargaron 42 estimaciones de precipitación diaria NASA POWER/MERRA-2 para dos puntos y 21 fechas del 1 al 21 de marzo. El acumulado del 12 al 14 fue 8,78 mm en la celda consultada junto al puente. El boletín terrestre de SENAMHI registra 78,3 mm durante marzo en la estación Trujillo y un máximo de 27,5 mm el día 20. Lugar y periodo son distintos. La señal operativa compartida por A, B y C es el aviso 036 emitido el 14; las reconstrucciones de lluvia sirven de contexto. [NASA POWER](https://power.larc.nasa.gov/docs/services/api/temporal/daily/) · [Boletín de SENAMHI, tabla 2](https://www.senamhi.gob.pe/load/file/03701SENA-46.pdf)
- **Vías.** El recorte conserva 29 registros de la PE-1N de Provías Descentralizado que intersectan la ventana del corredor, incluidas calzadas paralelas. Se descargaron además cuatro puentes del MTC. La capa de la vía incluye registros actualizados en febrero de 2018. El colapso histórico del puente Virú el 18/03 se verifica por separado. En marzo de 2017 el tránsito pesado en la garita de Virú cayó 25,6 % interanual. La cifra se refiere al tráfico del mes, con múltiples interrupciones regionales; no cuantifica el impacto de una llamada. [Red vial](https://gis.proviasdes.gob.pe/server/rest/services/Mapa_Interv_GMS_3_MIL1/MapServer/5) · [Tránsito pesado, INEI](https://www.inei.gob.pe/media/MenuRecursivo/noticias/nota-de-prensa-n103-2017-inei_1.pdf)
- **Mercados.** Tres registros del directorio censal de 2016, con nombre, dirección y puestos: Mercado Central de Chao, Mercado Modelo de Virú y Mercado Zonal Palermo de Trujillo. Los datos figuran en la página física 103 del PDF. El código comprueba las tres filas contra el texto original. El censo describe mercados, no clientes de la Caja ni ventas perdidas. [Directorio del INEI](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf)
- **Rutas de los negocios.** Se simularon diez negocios por distrito. Cada negocio y cada mercado tiene un punto de acceso aproximado sobre la PE-1N del distrito. La geometría corta la latitud del puente únicamente junto al cruce inventariado. Para la ruta principal se considera que un envío cruza si sus dos puntos caen en lados opuestos. Estos puntos representan accesos logísticos de un escenario, no locales geocodificados, trayectos GPS ni un cálculo puerta a puerta. El curso de 2017 y los desvíos reales podrían diferir. A se evalúa dentro de una misma alerta regional, sin diferencias distritales históricas comprobadas. Esto limita la generalización a otras alertas.

## Cómo evaluar si podría tener un impacto grande

El insumo relevante que falta en la Caja es la **frecuencia de despachos comprometidos que una llamada efectivamente podría recuperar**. Para un piloto pequeño: registrar, antes de conocer el desenlace, el pedido, la reserva declarada, la ruta o el proveedor alternativo y qué podría hacer el asesor. Contrastar luego con la fecha de entrega y los días efectivos de faltante. Para medir el efecto de contactar, se necesitará una comparación creíble entre intervenciones; conocer el desenlace de los llamados no basta. Estimar el valor del margen o merma evitada y restar el costo de recoger y mantener datos de ruta. Sin esa información no se puede convertir +0,31 en soles ni en mora evitada.

## Archivos y reproducción

| Archivo | Contenido |
|---|---|
| `protocolo.md` | Criterios y supuestos fijados antes del primer cálculo. |
| `datos/fuentes.csv` | URL exacta, tamaño, uso y huella SHA-256 de cada descarga. |
| `datos/originales/` | PDFs y HTML oficiales, series originales de precipitación y capas de vías y puentes. |
| `datos/lluvia_marzo_2017.csv` y `datos/mercados_cenama_2016.csv` | Tablas normalizadas para consulta. |
| `resultados/negocios_30.csv` | Negocios ficticios, accesos, ruta declarada, ruta del escenario, puntajes y desenlaces potenciales. |
| `resultados/top10.csv` y `resultados/comparacion.csv` | Listas auditables con los indicadores útil y afectado; resultados por método. |
| `resultados/sensibilidad.csv` y `resultados/desempates_100.csv` | Diez escenarios y prueba de empates. |

Con Python 3.10 o posterior, desde esta carpeta:

```shell
python ensayo.py
```

El ensayo completo funciona sin internet ni dependencias externas al usar las descargas incluidas. Para volver a consultar las fuentes, `python descargar.py` requiere conexión, `requests` y `pypdf`. Los servidores pueden actualizar sus capas. Las huellas del paquete identifican la versión usada aquí.
