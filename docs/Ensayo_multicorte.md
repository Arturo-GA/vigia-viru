# ¿Vigía identificó una oportunidad que el analista pasó por alto?

**En estos dos episodios, ninguna.** Dos evaluaciones independientes con IA en rol de analista encontraron, sin ver el resultado del software, los mismos grupos y el mismo orden que la mejor asignación verificable. La regla de urgencia de la primera demo llegó a menos negocios. Los avisos documentan interrupciones reales. Las fichas permiten evaluar decisiones sobre pedidos ficticios. Ninguna de las fuentes permite identificar una entrega real que el equipo haya salvado.

## Dos episodios de Piura

| Documento público | Cuatro tramos clasificados como interrumpidos por esa edición |
|---|---|
| 7 de abril de 2017. El boletín de las 10:00 describe el estado de las vías. | Paimas–Puente Paraje (PE-1NT, km 26), Catacaos–La Unión (PE-1NK, km 128), Óvalo Bayóvar–Bappo (PE-04, km 5 y 19 de una misma ruta) y Sullana–El Alamor (PE-1NN, km 52). [COEN 115, pág. 3](https://www.mindef.gob.pe/informacion/documentos/BOLETIN%20INFORMATIVO%20N115.pdf#page=3) |
| 23 de abril de 2023. El informe de las 06:50 incluye una tabla actualizada a las 00:05. | Quebrada San Francisco en Tambogrande–Chulucanas (PE-1NR), sector Morropón (PE-02C), La Mina (PE-04) y La Sullanera (PE-02A). Para La Mina el informe consigna la alternativa por Catacaos, La Unión y Sechura. [COEN 1328, pág. 21](https://portal.indeci.gob.pe/wp-content/uploads/2023/04/INFORME-DE-EMERGENCIA-N%C2%BA-1328-23ABR2023-LLUVIAS-INTENSAS-EN-EL-DEPARTAMENTO-DE-PIURA-109-DEE-1.pdf#page=21) |

El 26 de abril de 2023 el COEN volvió a reportar esas interrupciones. Es un control posterior del mismo episodio. La simulación del 23 usa únicamente su propio parte. La concurrencia corresponde al estado recogido en la tabla, no al instante en que empezó cada cierre. [COEN 1380](https://portal.indeci.gob.pe/wp-content/uploads/2023/04/INFORME-DE-EMERGENCIA-N%C2%BA-1380-26ABR2023-LLUVIAS-INTENSAS-EN-EL-DEPARTAMENTO-DE-PIURA-115-DEE.pdf)

Verificamos los ocho registros contra los dos PDF oficiales descargados. El [verificador de fuentes](../herramientas/verificar_partes_multicorte.py) coteja la edición, página, tramo, estado y, cuando corresponde, el desvío con la transcripción de la demo. Se puede repetir con Python, pypdf y Node desde la raíz mediante `python herramientas/verificar_partes_multicorte.py --directorio ../tmp --descargar`. Comprueba estas dos ediciones concretas. El trabajo de extraer y cotejar documentos inéditos es un desarrollo distinto.

Usamos seis sedes de mercado y ocho grupos en cada episodio. Los mercados son el Modelo de Piura, Central de Catacaos, Central de Castilla, Central de Tambogrande, Modelo de Sullana y Centro de Abastos La Unión. Las rutas de los pedidos, relaciones entre operadores, verificaciones del proveedor, capacidad y plazos son hipótesis del ensayo. Las fuentes de ubicación solo documentan los establecimientos. [Diagnóstico provincial, cuadro 60](https://cdn.www.gob.pe/uploads/document/file/6741606/5847910-diagnostico-brechas-infraestructura-o-acceso-servicios-2026-2028.pdf?v=1722903565) · [Municipalidad de Sullana](https://www.gob.pe/institucion/munisullana/sedes) · [Diagnóstico local](https://siar.regionpiura.gob.pe/documentos/siales/sialpiura/repositorio/php0vXZ5M.PDF)

## Comparación bajo las mismas reglas

Un solo asesor puede hacer tres verificaciones consecutivas de doce minutos, contadas desde la recepción simulada al publicarse el parte. Cada verificación corresponde a un grupo con un pedido modificable y una segunda entrega viable. Tiene que terminar a más tardar a la hora límite. Los negocios de distintos grupos son disjuntos en este ejercicio. Se maximiza el número de comercios con verificación posible a tiempo. Entre secuencias igualmente buenas se elige la primera en orden alfabético.

Los dos comparadores recibieron la información vial y comercial, el plazo y las reglas por separado, sin los resultados del otro ni los del programa. Se les permitió calcular. Reutilizaron las fichas de ambos episodios en la misma evaluación. Son dos ejercicios de escritorio con IA en rol de analista. En la web los grupos del ensayo y las fichas acordadas están [en el archivo de datos](../demo_viru/dist/multicorte-datos.js).

| Método | 2017 · orden y comercios | 2023 · orden y comercios |
|---|---:|---:|
| Regla anterior de priorizar el pedido elegible que vence primero, repetida tres veces | A → B → C · 38 | B → C → D · 46 |
| Comparador ciego 1 | D → B → C · 42 | H → C → D · 50 |
| Comparador ciego 2 | D → B → C · 42 | H → C → D · 50 |
| Mejor secuencia factible, contrastada por enumeración independiente | D → B → C · 42 | H → C → D · 50 |

En 2017, A (Catacaos, 8 negocios) y D (Sullana, 12) compiten por la primera gestión. Ambos vencerán antes de que pueda acabar una segunda. Elegir D aporta cuatro verificaciones potenciales más. En 2023 ocurre lo mismo con B (Piura, 12) y H (Sullana, 16). Ambos comparadores encontraron los dos cambios. En ambos años E (Tambogrande) parece disponer de otra empresa, pero la segunda carga depende igualmente de una vía interrumpida. Ningún comercio situado fuera del plan de ambos comparadores aparece en el plan óptimo.

**Qué se midió del sistema anterior.** El lector de la primera demo se diseñó exclusivamente para el tramo de práctica T-01. Rechazó las ocho fichas normalizadas con códigos viales nacionales. La comparación numérica anterior da a todos los métodos los hechos viales ya transcritos, incluidas las restricciones del expediente. La columna de 38/46 aplica el criterio original de urgencia con el reloj y los cupos nuevos. Los resultados de 42/50 corresponden a un cálculo de planificación.

**Sensibilidad del reloj.** El 23 de abril transcurrieron 6 h 45 min entre la actualización de la tabla y la emisión. Si se dedican 12 min antes de atender pedidos a confirmar el estado vial y los plazos de los pedidos permanecen fijos, el máximo de 2023 baja de 50 a **34** (C y D). Este retraso es un supuesto. El boletín no acredita que un proveedor haya contestado a esa hora. Un comparador también señaló que A y B comparten acopiador. Si un acuerdo permitiera validar ambos pedidos con una sola gestión a los 12 min, la cobertura hipotética de 2023 sería 57 con A+B, C y D. Haría falta verificar delegación y plazos por pedido antes de cambiar esa regla.

## El enfoque nuevo: comprobar el respaldo antes de la temporada

Una ruta que sirve de desvío en un episodio puede cortarse en otro. El tramo Catacaos–La Unión ofrece ese contraste en los documentos. La Caja puede usarlo para cuestionar una propuesta de contingencia antes de dedicarle recursos. Debe comprobar si el segundo transportista usa el mismo acceso y si dos proveedores están comprometiendo la misma reserva física.

El plan preventivo de la demo usa **una cartera aparte de 24 comercios ficticios**, 14 de Tambogrande y 10 de Piura. Una plaza equivale a una entrega por comercio dentro del plazo. El plan actual supone que el desvío alcanza para 24 si es utilizable. En el escenario de 2023 el parte acredita la mención del desvío, mientras que su aptitud para esos camiones, las cantidades y el plazo son simulados. Para los tres escenarios se selecciona la combinación que maximiza el menor número con respaldo y, en empate, la de menor costo. No se asignan probabilidades a los episodios.

| Decisión de ejemplo | Costo supuesto | Peor cobertura entre los tres escenarios |
|---|---:|---:|
| Mantener el respaldo vial actual | S/ 0 adicionales | 0 de 24 |
| Agregar un transportista que usa el mismo desvío | S/ 600 | 0 de 24 |
| Confirmar 12 plazas de reserva local y separar existencias para 6 comercios distintos | S/ 1.800 | 18 de 24 |
| Almacén sin confirmar. Elegir únicamente las existencias disponibles en los puestos | S/ 600 | 6 de 24 |

Los S/ 1.800 son un costo hipotético, equivalente a S/ 100 por comercio con respaldo adicional en el peor escenario. El retorno exige medir cuánto capital o margen conserva el comerciante al ejecutarse la alternativa, descontar costos, y por separado cuánto gana o evita perder la Caja en su cartera. La autoridad para contratar, financiar o coordinar la reserva también debe confirmarse.

**Prueba que justificaría seguir.** Con una asociación y un operador voluntarios, conseguir dos ofertas con ubicación, cantidad disponible, vigencia, tiempo de última milla y costo total. Reproducir ambos partes ante un especialista con acceso a los mismos documentos. Verificar con los operadores si la herramienta descubre una duplicación de capacidad o un acceso común que cambie una decisión presupuestal. Si el proceso habitual ya encuentra los mismos conflictos al mismo costo y a tiempo, esa experiencia no justificaría financiar un producto separado.

La [demo](https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1) permite cambiar presupuesto, capacidad, escenario y medidas. Para reproducir los cálculos desde la raíz, ejecutar `node herramientas/probar_multicorte.cjs`. El contraste numérico usa un [oráculo independiente](../herramientas/oraculo_simultaneo.cjs) de la lógica de la interfaz.
