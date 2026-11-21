# Cómo se decide qué financiar

## Alcance y evidencia

El piloto compara el mercado Luis Alberto Sánchez de Puente Virú, el Mercado Modelo de Chiclayo y el Mercado de Abastos José Balta de Chiclayo. Sus 107, 910 y 524 puestos en funcionamiento corresponden al directorio de 2016. Los 15, 8 y 7 clientes y los saldos S/ 180 000, S/ 150 000 y S/ 130 000 son ficticios. Los clientes forman parte de los 20, 40 y 30 participantes de los respectivos ejemplos. Las ubicaciones de los clientes son simuladas. [Directorio INEI, páginas 103 y 107](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf) · [Plan preventivo de Chiclayo](https://www.gob.pe/institucion/munichiclayo/noticias/1413591-para-aprobacion-elaboran-plan-de-contingencia-y-continuidad-operativa-para-proteger-a-los-mercados-ante-la-ocurrencia-de-el-nino-costero) · [Peligro en Puente Virú](https://sigrid.cenepred.gob.pe/sigridv3/documento/4101) · [Mapa](cartografia.md)

## Cuenta de cada medida

1. Riesgo local de inundación en la ventana de siete días y probabilidad base de impago a doce meses se definen por mercado. La regresión estima el incremento del impago si ocurre el evento en función de la merma y el cierre. Se ponderan ambos estados y se multiplica la probabilidad media por el saldo y la fracción que quedaría sin recuperar (LGD). Se calcula la diferencia de pérdida esperada de la cartera existente con y sin medida.
2. El precio bruto sale de una cotización simulada. El gasto de la Caja es el precio menos el aporte directo de un proveedor, limitado al precio. Solo se descuenta una vez. Si el aporte fuera contingente al evento o exigiera una contrapartida no presupuestada se debería cambiar el escenario. En el simulador se supone firme para tomar la decisión y se paga la medida aunque no llueva.
3. Las compras adicionales corresponden a compras atribuibles a disponer de protección. La fracción financiada por la Caja, multiplicada por los meses de saldo equivalente divididos entre doce, se convierte en saldo promedio incremental. Los meses equivalentes permiten reflejar amortización. Se aplica el margen anual después de fondeo, operación y pérdida esperada de la nueva cartera. Se cuenta solo crédito que no se habría colocado de otro modo. Las hipótesis de compras son importes medios para el horizonte indicado; no se vuelven a multiplicar por la probabilidad de inundación.
4. Beneficio bancario esperado = pérdida evitada en créditos vigentes + margen incremental − gasto de la Caja. Para un comerciante, la merma evitada es probabilidad local × stock a costo × reducción de la fracción dañada. Las compras, el crédito nuevo y la inversión externa independiente se muestran en sus propias unidades. Un proveedor que equipa su flota por su cuenta solo reduce el gasto bancario si además cubre una partida concreta del proyecto.
5. El optimizador prueba combinaciones de hasta una medida por mercado, dentro del dinero propio de la Caja y del plazo. Incluye la opción de reservar fondos. Se asume ejecución en paralelo, capacidad disponible y participantes distintos entre sedes. Si dos sedes compiten por la misma capacidad se debe comprobar su disponibilidad antes de comprometer el plan.
6. La sección de campaña multiplica el resultado de la medida explorada por un número editable de sedes iguales y resta el costo común una vez. Es una prueba de sensibilidad. Para una campaña real se suman medidas específicas por mercado y se añade el costo común. El cálculo de doce meses se expresa en soles nominales con una simplificación del saldo promedio.

## Escenarios de partida

| Decisión destacada | Financiamiento propio | Cuenta a doce meses |
|---|---:|---|
| Virú · Almacén | S/ 1 200 | S/ 6 300 de pérdida sin medida frente a S/ 4 950 con medida. Beneficio neto S/ 150. |
| Modelo · Estantes con compras | S/ 900 | S/ 825 evitados + S/ 600 de margen − S/ 900 = S/ 525. Compras adicionales S/ 24 000, mitad financiada y doce meses equivalentes al 5 % neto. |
| Balta · Barrera con proveedor | S/ 300 | S/ 780 evitados − (S/ 1 400 − S/ 1 100 de aporte) = S/ 480. |
| Modelo y Balta con ambos efectos | S/ 1 200 | S/ 1 605 evitados + S/ 600 de margen − S/ 1 200 de gasto = S/ 1 005. |

Con ambos efectos se simulan 70 plazas en esos dos mercados. Con compras que sostengan el saldo equivalente solo tres meses, el margen del Modelo cae a S/ 150 y su medida deja S/ 75. El mercado elegido depende de los demás supuestos activos.

## Modelo y reproducción

Regresión lineal sin intercepto de la tasa adicional de impago sobre la merma y los días de cierre. Se ajusta con 1 500 cohortes sintéticas, cada una con 500 sorteos de impago. En 300 cohortes de otra semilla el error absoluto medio de la tasa fue 1,10 puntos porcentuales, frente a 3,19 usando el promedio de entrenamiento. La evaluación solo demuestra que recupera regularidades del generador. Los efectos de la medida en el daño, las compras y los aportes se plantean explícitamente como hipótesis.

Desde la raíz, usa `python demo_viru/preparar.py` para ajustar con semilla fija y regenerar los datos, y `python demo_viru/cuaderno.py` para empaquetar el cuaderno y el HTML autónomo. El servidor web sirve los mismos archivos que el puerto 8000 del Codespace.

## Piloto

### Qué desencadena una nueva decisión

Una agencia recibe una carta para cubrir parte del precio de una medida. En **Evidencia → Probar una oferta del proveedor de José Balta**, el coste total de la barrera procede de la cotización simulada y el aporte procede de una carta independiente. Cambiar la carta invalida el cotejo anterior. Solo cuenta el importe firmado, vigente en la fecha de reunión y cotejado con su texto. El motor repite la comparación con el presupuesto y plazo elegidos. Esta prueba conserva los demás supuestos iniciales y excluye las compras nuevas para aislar el efecto de la carta.

En el piloto la clave de un expediente sería mercado + episodio. Una nueva emisión o cancelación del aviso, o una modificación de la carta, conservaría la versión anterior y activaría una sola revisión. Fichas con condiciones ambiguas, ausencia de firma, o vigencia desconocida requerirían revisión. El agente documental propuesto leería únicamente documentos autorizados y devolvería campos, cita y referencia de página. Una plantilla permite completar manualmente el mismo flujo. La agencia confirma las condiciones y el comité aprueba la inversión.

Para evaluar el modelo de lenguaje mediríamos precisión de campos, aportes indebidamente aceptados y minutos por expediente incluyendo correcciones. Para evaluar lluvia satelital compararíamos decisiones por episodio y mercado con y sin esa capa, a igual presupuesto y descontando la demora de publicación. El valor incremental tendría que cubrir el costo recurrente de obtener, almacenar y revisar los datos.

### Evidencia de campo

Antes de recomendar un gasto, obtener del responsable una cotización segura con capacidad y fechas, comprobar protección pública o privada ya disponible, anotar quién aportaría dinero y qué ocurre si se cancela. En 48 h registrar en la plantilla pedidos previstos, reservas, órdenes verificables y acuerdos sujetos a condiciones. A los 30/90 días revisar entregas, precios, inventario y reapertura frente a puestos similares con entrada posterior. A 6–12 meses verificar saldo adicional, pagos y capital privado realmente desembolsado. Comparar asignaciones con una regla por saldo y con una por alerta distrital. Las preguntas de campo y el concepto están en la [hoja del piloto](../docs/Viru_piloto_48h.xlsx) y el [formulario preparado](../docs/Concepto_24.md).
