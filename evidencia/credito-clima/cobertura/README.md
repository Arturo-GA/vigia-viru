# Tres incidencias que conviene verificar antes de comprometer recursos

En una consulta de noviembre de 2026, las 50.676 filas nacionales de GEOSINPAD de 2024 y 2025 devolvieron cero en los seis campos de daños a caminos rurales, carreteras y puentes. En esos mismos años, Provías Descentralizado registró desbordes y huaicos en dos rutas del norte. Ambas atraviesan provincias donde Caja Trujillo ya tenía oficinas con créditos. Un equipo de Riesgos que dependiera de los seis campos podría omitir estas rutas. El cruce sirve para pedir verificación local y comprobar si algún negocio usa el tramo.

## ¿Qué encontró cada entidad?

| Provincia y distrito | Registro de Provías | Fecha de ocurrencia / rehabilitación | Cartera provincial previa |
|---|---|---|---:|
| Tumbes, San Juan de la Virgen | Desborde de río o acequia, TU-101, km 45+400 | 12 / 14 feb. 2024 | S/28,28 millones |
| Cutervo, Querocotillo | Huaico, CA-114, km 49+200 a 49+400 | 26 / 27 feb. 2025 | S/39,54 millones |
| Cutervo, Querocotillo | Huaico, CA-114, km 26+680 a 26+780 | 7 / 7 mar. 2025 | S/39,54 millones |

En los tres casos buscamos cualquier evento de GEOSINPAD del mismo departamento, provincia, distrito y día, independientemente del peligro declarado. Encontramos cero coincidencias. Repetimos la búsqueda con el día siguiente, que figura en el campo alternativo de fecha UTC de Provías, con idéntico resultado. Los saldos corresponden a todos los créditos directos contabilizados en oficinas de la provincia el septiembre anterior. La porción expuesta en cada ruta y las pérdidas de clientes son desconocidas. La repetición del saldo de Cutervo identifica la misma cartera provincial.

## ¿Qué tan extendido es el problema de cobertura?

| Qué cuenta la capa pública de Provías durante 2024–25 | Provincias del Perú con saldo de Caja Trujillo | Provincias del norte con saldo de Caja Trujillo |
|---|---:|---:|
| Fichas de clase emergencia vial, todas las causas | 164 en 10 provincias | 93 en 3 provincias |
| Con causa explícita de desborde o huaico | 21 (2 desbordes y 19 huaicos) | 3 (1 desborde y 2 huaicos) |
| Con pérdida o erosión de la plataforma vial | 71 (28 pérdidas y 43 erosiones) | 33 (25 pérdidas y 8 erosiones) |

Las cifras del norte ya están incluidas en el total del Perú. El norte comprende Amazonas, Áncash, Cajamarca, La Libertad, Lambayeque, Piura, San Martín y Tumbes. Los 93 registros hallados corresponden a Cutervo (68), Chota (24) y Tumbes (1). Las 33 fichas por pérdida o erosión corresponden a Cutervo (21) y Chota (12). Atribuir un caso de erosión, derrumbe o deterioro de puente a El Niño requeriría información adicional.

La capa de Provías cubre proyectos concretos de su competencia. Las fichas pueden identificar varios kilómetros de una misma emergencia. La evidencia confirma presencia en tramos identificados. Se desconoce cuántas incidencias adicionales hubo fuera de los proyectos con ficha. El estado actual del tránsito puede reflejar la rehabilitación posterior. Los registros reunidos después del suceso tampoco permiten establecer cuántas horas de anticipación habría tenido el banco.

## Cómo reproducirlo

Con Python 3 y la biblioteca `xlrd`, ejecutar en esta carpeta `python verificar.py --cache RUTA_EXTERNA`. La primera ejecución descarga las hojas SBS de septiembre de 2023 y 2024 y las dos capas oficiales. El análisis cuenta una provincia si el saldo de créditos directos de las oficinas de CMAC Trujillo en esa provincia era positivo el septiembre anterior al evento. Conserva las fichas con clase EV, agrupa por código oficial de causa y coteja los dos días de ocurrencia en los tres expedientes. Los archivos de origen se almacenan en la carpeta de caché indicada.

El archivo `fuentes.csv` identifica las descargas y su huella SHA-256. Para las capas dinámicas, la huella se calcula sobre los atributos utilizados, ordenados por identificador, según detalla el código. `control_geosinpad.csv` cuenta filas nacionales y verifica si algún campo vial es positivo o nulo. `provincias.csv` separa cada provincia, año y causa. `causas.csv` reúne los totales por nivel territorial. `expedientes.csv` conserva los tres identificadores de Provías y los resultados de ambos cruces por fecha.

Fuentes oficiales. [Provías Descentralizado](https://gis.proviasdes.gob.pe/server/rest/services/Emergencias_Viales_1/MapServer/0) · [GEOSINPAD](https://geosinpad.indeci.gob.pe/indeci/rest/services/Emergencias/EMERGENCIAS_SINPAD/MapServer/0) · [SBS septiembre 2023](https://intranet2.sbs.gob.pe/estadistica/financiera/2023/Setiembre/C-1234-se2023.XLS) · [SBS septiembre 2024](https://intranet2.sbs.gob.pe/estadistica/financiera/2024/Setiembre/C-1234-se2024.XLS)
