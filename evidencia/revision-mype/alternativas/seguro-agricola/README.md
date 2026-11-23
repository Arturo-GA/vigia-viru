# Asignación de acompañamiento ante pérdidas agrícolas

Antes de la campaña, ¿a qué tres departamentos con presencia previa de Caja Trujillo enviaría apoyo para que sus oficinas orienten a agricultores si se produce un siniestro? Para probar el valor de una priorización territorial, estimamos cuántos pequeños y medianos productores encuestados declararon pérdida total en una parcela por un fenómeno climático y respondieron que no habían sido beneficiarios de ningún seguro agropecuario en los últimos doce meses. Los conteos usan los factores de expansión oficiales de la encuesta.

La encuesta mide beneficio declarado de cualquier seguro agropecuario. No pregunta aquí por monto o fecha del pago, obligación de indemnizar, plazo vencido, necesidad efectiva de asesoría o relación con Caja Trujillo. Una pérdida individual no siempre activa un seguro catastrófico territorial. Ni estos conteos ni la suma de varios años son beneficiarios alcanzables o clientes del banco.

## Resultados

En 2022 los módulos financieros del INEI expanden a unos 29.019 pequeños y medianos productores que declararon haber sido beneficiarios de algún seguro, incluyendo encuestados sin pérdida climática total. El módulo de pérdidas identifica a unos 107.048 con pérdida total por uno de los cinco fenómenos considerados. Al cruzar ambos módulos por unidad agropecuaria, aproximadamente 3.254 figuran en los dos grupos (42 respuestas afirmativas entre 1.081 encuestados afectados). Dividir los dos totales sin cruzar sus registros produciría 27%, pero el porcentaje estimado de pérdida y beneficio declarados simultáneamente es 3%. Son estimaciones de una encuesta, con incertidumbre muestral.

| Año de encuesta | Prioridad por regresión con las mismas variables | Prioridad por el modelo de árboles | Conteo ponderado en los tres departamentos, regresión / árboles |
|---|---|---|---:|
| 2023 | Cajamarca, Junín, Ayacucho | Cajamarca, Junín, Áncash | 51.150 / 49.998 |
| 2024 | Puno, Cajamarca, Cusco | Cusco, Puno, Cajamarca | 70.352 / 70.352 |

Los árboles obtuvieron 1.152 menos en la comparación acumulada frente a la regresión. La última encuesta conocida captó 51.150 y 66.333 en los respectivos años. La media de hasta tres mediciones captó 51.150 y 35.477. Había 15 departamentos factibles para la decisión de 2023 y 18 para la de 2024. El estudio tiene dos períodos de evaluación, pocos años de entrenamiento y un cambio de marco de muestreo de ENA en 2023. Este resultado desaconseja construir una demo de IA para esta asignación.

## Diseño y reproducción

1. Se unieron los módulos oficiales de pérdidas totales en parcelas (capítulo 200B_1) y servicios financieros (capítulo 900) de las ENA 2015–2019 y 2022–2024. Se seleccionaron encuestas completas de pequeños y medianos productores con respuesta conocida a P905. Se consolidó cada productor que reportara huayco o deslizamiento, inundación, helada, granizo o sequía en alguna parcela. Se evitaron duplicaciones por cultivo o parcela.
2. Se agregaron estimaciones por año y departamento. Para anticiparse a los doce meses por los que pregunta la encuesta de año Y, fijamos la decisión el 1 de enero de Y−1. Son elegibles departamentos con oficina de Caja Trujillo en septiembre de Y−2. Solo ingresan al entrenamiento y a los predictores encuestas de Y−3 o anteriores. Así, las decisiones frente a las ENA 2023 y 2024 se sitúan el 1 de enero de 2022 y de 2023. No se presupone que la ENA 2022 estuviera disponible a principios de 2023. La prueba usa las cifras históricas publicadas y no reconstruye versiones revisadas de cada corte.
3. Se evaluaron la última medición, la media de hasta tres encuestas, una regresión regularizada y un bosque aleatorio poco profundo. Los predictores incluyen población, pérdidas, brechas ponderadas y observaciones previas, además del número previo de oficinas de la Caja. Ambos modelos utilizaron las mismas variables y restricciones de disponibilidad. El cuadro cuenta encuestados nacionales, independientemente del banco con el que trabajan.
4. `python ensayo.py` reproduce el ranking desde los agregados incluidos. Para reconstruir los agregados desde los microdatos oficiales, ejecutar `python descargar.py` y después `python ensayo.py --reconstruir`. Se requieren `requests`, `pyreadstat`, `numpy`, `pandas`, `scikit-learn` y `threadpoolctl`. La descarga solicita 16 ZIP públicos. El fichero `sbs_fuentes.csv` enlaza las planillas de oficinas usadas para construir `agencias_previas.csv`.

[Microdatos del INEI](https://proyectos.inei.gob.pe/microdatos/) · [Cuestionario oficial ENA 2022, preguntas P224E y P905–906](https://proyectos.inei.gob.pe/iinei/srienaho/Descarga/DocumentosMetodologicos/2022-62/01_CUESTIONARIO_PEQUENOS_MEDIANOS_2022.pdf) · [Descripción oficial del Seguro Agrícola Catastrófico](https://www.gob.pe/institucion/midagri/campa%C3%B1as/19256-seguro-agricola-catastrofico-sac)
