# ¿La IA elige mejor las agencias donde ofrecer un cupo de emergencia?

La oferta permite a un cliente elegible saber antes de invertir si tendrá acceso a capital cuando se confirme una inundación. El experimento aleatorizado de BRAC en Bangladesh comparó esa oferta con el proceso habitual en 200 agencias. Encontró un incremento del 18 % en la superficie que las familias dedicaron al cultivo. La rentabilidad mensual por miembro aumentó alrededor del 4 %. La estimación para la utilidad mensual total por sucursal fue imprecisa y los costos administrativos quedaron fuera del cálculo. Las tablas VI y IX muestran por qué resulta interesante comparar segmentos de clientes que ya son elegibles. [Artículo](https://doi.org/10.3982/ECTA19127)

Hicimos dos ensayos propios con las encuestas reales que los autores comparten. Excluimos los registros administrativos de crédito, que en la réplica pública están sustituidos por datos sintéticos. La decisión hipotética es a qué mitad de las agencias ofrecer un programa, con el mismo cupo de agencias por política. Las etiquetas representan inversión de los hogares. Cada agencia recibe igual peso. [Datos y documentación del investigador](https://zenodo.org/records/8408320)

| Resultado | Entrenamiento y evaluación separados | ¿Cambió la selección? | Efecto adicional estimado por agencia seleccionada |
|---|---|---|---|
| Haber sembrado en 2016 | 99 agencias de entrenamiento, 101 de evaluación con 1.509 personas | Frente a la regla de inundaciones históricas, el modelo cambió 31 de 50 agencias | +1,55 puntos porcentuales. Intervalo exploratorio por agencia del 95 % de −6,03 a +9,14. |
| Haber comprado al menos un activo para el negocio en la campaña de 2017 | Entrenamiento en 99 agencias de 2016, evaluación en 96 agencias distintas de 2017 con 1.433 personas enlazadas | Frente a la regla de actividad comercial e inundaciones, el modelo cambió 21 de 48 agencias | −1,13 puntos porcentuales. Intervalo exploratorio por distrito del 95 % de −5,33 a +2,61. Frente a la regla de historial de inundaciones la diferencia fue −0,40 puntos. |

### Cómo se llegó al resultado

Se dividieron las agencias por un hash de su identificador. Un modelo lineal con regularización ajustado por separado en las agencias de tratamiento y control predice el **efecto adicional de ofrecer el producto**. Para compras se usaron cinco características medidas antes del programa, entre ellas proporción de hogares con ingresos de negocio, exposición histórica a inundaciones y créditos múltiples. La regla comercial multiplica la proporción de hogares con ingresos de negocio por uno más la frecuencia histórica de inundación. Los dos métodos de compras y la política territorial alternativa reciben los mismos antecedentes. Las selecciones se fijan antes de leer los desenlaces de evaluación.

Para estimar el efecto de cada selección se usa el contraste ajustado entre las agencias de tratamiento y control con probabilidad de asignación nominal de 0,5. El desenlace de siembra es el cambio respecto a la línea de base. El de compras es la proporción que declara algún gasto positivo en la adquisición de activos del negocio durante el periodo encuestado. En 2016 se suman compras por clase de activo. En 2017 se utiliza el total de compras de activos para el negocio. Las reparaciones y el valor del inventario existente se excluyen de esa medida. Este indicador propio difiere del monto agregado de inversión usado en el artículo. La encuesta permite conocer el periodo, sin establecer para cada operación si precedió a la crecida.

La evaluación de compras sigue a elegibles iniciales enlazados con la encuesta de 2017 en agencias originales que conservaron su asignación. Mide el efecto de la política a lo largo del seguimiento para esa cohorte. La selección de quienes responden, los cambios de instrumento entre años, quince distritos y la dependencia territorial limitan la precisión. Los intervalos de remuestreo mantienen fijas las políticas estimadas y tienen carácter exploratorio. Las dos pruebas usaron desenlaces distintos y no son confirmaciones independientes del mismo efecto.

### Reproducción

Descargar `replication.zip` desde el registro del autor. El MD5 que comprobamos fue `1163a8cfd0ed561c5bc985140f6af2b9`. Con Python, NumPy y pandas, desde esta carpeta:

```sh
python siembra.py ruta/replication.zip resultados
python compras.py ruta/replication.zip resultados
```

Se incluyen [las decisiones de siembra](siembra_por_agencia.csv) y [las de compras](compras_por_agencia.csv) agregadas por identificador de agencia. El equipo puede reproducirlas sin una cuenta en la Caja ni enviar información personal. Estos experimentos no miden retorno, mora ni efecto causal en Perú.
