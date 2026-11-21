# Virú · ensayo de atención

La cohorte principal conserva las identidades V01–V30, las señales declaradas y los desenlaces de la prueba de Virú. Los cuatro negocios urgentes son aquellos donde una gestión oportuna evitaría el faltante completo de existencias según el simulador original. El archivo original se usa sin reetiquetar.

El ensayo añade una ventana operativa ficticia por caso, elegida entre 18, 30, 42, 54, 72 y 90 minutos. Se genera con una semilla exclusiva, sin consultar la etiqueta, el inventario ni el distrito. Se cierra una atención después de seis minutos. Se dispone inicialmente de 60 minutos. Todas las colas omiten a quien ya no podría llegar al cierre de su ventana. El orden de empate es el orden compartido del primer ensayo.

Se contrastan tres órdenes: alerta regional por distrito con empate, días de inventario ascendentes y probabilidad estimada por regresión logística. Esta usa días de reserva, un cambio de pendiente para reservas superiores a un día y la declaración del cruce del puente (sí, no o sin confirmar). El objetivo de entrenamiento es el faltante evitable simulado. Se entrenan 1.000 cohortes centrales de 30 negocios con semillas 800000–800999. Se evalúan después 500 cohortes con semillas 900000–900499. Ninguna contiene la semilla principal 20170314. El reloj es común a los tres métodos y no entra al ajuste. No se ajustan los criterios según los resultados.

La métrica principal es el recuento de negocios urgentes completados antes o en el minuto límite. Se informa también la cobertura de urgentes, los días-negocio de faltante que se evitarían y las comparaciones por pares. Las gestiones se simulan igualmente efectivas bajo cada orden si se completan a tiempo. Los reportes por mercado y el registro manual sirven para mostrar el flujo y no dan una bonificación de tiempo en la comparación. Un mercado compartido no prueba un despacho compartido.

El margen por día y los parámetros financieros o de difusión son supuestos editables. La mejora financiera de la Caja y el número futuro de beneficiarios requieren una comparación con la atención habitual. No se extrapola a las regiones el resultado de la cohorte de 30.

## Qué cambia con el Comunicado n.º 5

La demo de Virú necesita **cero bases de Caja Trujillo**. Ya contiene el aviso histórico de SENAMHI, la vía y el puente de Provías, los mercados de referencia del INEI y 30 comercios ficticios. La ruta habitual, el inventario y el plazo de acción de cada comercio son simulados. El aviso activa el turno. El modelo ordena por inventario y cruce declarado. La mesa usa el plazo para decidir si aún cabe la gestión. Las fuentes públicas permiten ubicar el riesgo, pero conocer la situación del pedido requiere una declaración del comerciante. [Fuentes archivadas](../prueba_viru/datos/fuentes.csv)

### Cuánto vale tener la ruta a tiempo

Se repitió el turno con 500 grupos de 30 negocios simulados distintos de los de entrenamiento. En cada grupo se mantuvieron los mismos negocios, resultados, plazos y desempates para todos los métodos. El inventario y los plazos ya estaban disponibles al inicio. La columna derecha es el promedio de negocios urgentes cuya gestión termina a tiempo durante una hora.

| Información al iniciarse el aviso | Urgentes por turno |
| --- | ---: |
| Aviso distrital | 0,822 |
| Inventario disponible | 1,418 |
| IA con inventario y las declaraciones de cruce ya recogidas | 1,594 |
| IA con inventario y todos los cruces sin confirmar | 1,418 |
| IA si obtener las declaraciones retrasa 5 minutos el inicio de las gestiones | 1,456 |
| IA si obtener las declaraciones retrasa 15 minutos el inicio de las gestiones | 1,178 |

Los retrasos son supuestos de prueba para **todo el grupo**. El reloj y los plazos corren durante la espera. Tras ella se dispone de las mismas declaraciones, con sus errores y omisiones originales. No se midió cuánto tardaría un asesor real. Los 500 grupos proceden del mismo simulador, por lo que estos resultados miden la sensibilidad del diseño y requieren validación en campo. Se reproducen desde la raíz del repositorio con `python demo_viru/insumos.py`.

### Decisión para la propuesta

1. **Durante la inmersión.** Preguntar a los Owners cómo ordenan los contactos hoy, si el inventario y el plazo ya se conocen y qué cambio concreto puede facilitar un asesor antes del despacho. En esta etapa bastan sus respuestas sobre el proceso.
2. **En el formulario.** Presentar una demo autónoma e indicar como insumo opcional la descripción del flujo actual, el rol que puede intervenir y un ejemplo ficticio de gestión. La Caja evaluará los recursos para la presencial. El alcance funciona aunque el equipo reciba cero registros.
3. **En la presencial.** Día 1, ensayar con agentes o comerciantes voluntarios cuánto tarda obtener días de reserva, cruce habitual (sí, no o sin confirmar) y última hora para cambiar un pedido. Día 2, comparar distrito, inventario e inventario con cruce usando igual tiempo total, incluida la recogida. Registrar si se pudo contactar, qué acción se acordó y si el comerciante confirmó el desenlace. Si el pedido vence después del segundo día, dejar el resultado pendiente de seguimiento.
4. **Decidir si escalar.** Proponer recoger la ruta en contactos habituales y comenzar con el inventario disponible cuando llegue el aviso. Conservar la IA si aporta gestiones oportunas adicionales sobre inventario una vez descontado el tiempo de actualización. Antes de estimar soles o beneficiarios regionales, medir pedidos efectivamente recuperados, margen protegido y costo por gestión adicional.
