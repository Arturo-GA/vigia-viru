# Qué calcula el comité

El escenario representa una decisión hoy, ante la posibilidad de que un mercado se inunde en los próximos siete días. El efecto crediticio se observa a doce meses. Cada mercado tiene su propia probabilidad local, un saldo colectivo y tres medidas. El optimizador contempla también reservar presupuesto.

## Fuentes y supuestos

Los tres nombres y los puestos activos históricos proceden del [directorio INEI de mercados de abastos de 2016, página impresa 103](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1447/libro.pdf). La evaluación de [CENEPRED sobre Puente Virú](https://sigrid.cenepred.gob.pe/sigridv3/documento/4101) sustenta la elección del sector. El [fondo cartográfico](cartografia.md) se sirve desde el repositorio. Cada punto verde es ficticio. El archivo `insumos.py` especifica saldos agregados, inventario de los participantes, costos, días de cierre, probabilidad local y merma de cada escenario. La alerta regional y la probabilidad de que un mercado se inunde en siete días tienen distinto alcance.

Los plazos de preparación de 6, 12 y 24 h (estantes, depósito y barrera) son supuestos de ejecución en paralelo con capacidad disponible. Antes de contratar se comprueban rutas accesibles, seguridad, capacidad, administración del mercado, financiación existente, responsables y tiempo efectivo. El daño depende del evento y del emplazamiento. Una barrera requiere evaluación técnica y autorización. La medida deja de ser elegible cuando no alcanza el tiempo.

## Pérdida del banco y del comerciante

1. La regresión estima el aumento de probabilidad de impago a doce meses si ocurre la inundación, a partir de la fracción del stock dañada y los días de cierre. Con daño cero y cierre cero el incremento vale cero.
2. `PD media = (1 − q) × PD base + q × PD si ocurre el evento`. La PD condicional se limita a 100 %. La fracción irrecuperable (LGD) incorpora recobros supuestos. La pérdida esperada se calcula como saldo × LGD × PD media.
3. El costo de la medida se paga tanto si ocurre el impacto como si pasa de largo. Ahorro neto de la Caja = pérdida sin actuar − pérdida con medida − costo de la medida.
4. El daño esperado al inventario del conjunto de comerciantes se calcula como q × stock a costo × merma si ocurre el impacto. Se informa por separado. La demo omite ingresos futuros, intereses de nuevos préstamos y daños a terceros; requerirían medición propia.
5. Se busca la mejor combinación de hasta una medida por mercado dentro del presupuesto y del tiempo. Se eligen beneficios netos positivos. Con el mismo beneficio se prefiere el plan más barato. La cartera del corredor se construye sin clientes compartidos.

## Dónde se usa aprendizaje automático

Regresión lineal sin intercepto, ajustada por mínimos cuadrados a 1 500 cohortes con impagos simulados, usando como objetivo la tasa de impago observada del grupo menos la PD base. Se probaron 300 cohortes adicionales de otra semilla. Cada cohorte genera 500 observaciones Bernoulli. El generador supone que el daño al stock y el cierre afectan la PD. Las pendientes ajustadas se redondean a dos decimales y ese mismo modelo se usa para la prueba y la demo. El error absoluto medio es de 1,10 puntos porcentuales, frente a 3,19 con el promedio de entrenamiento. Estos números miden la recuperación de la relación que se programó. Para uso real se necesitan episodios históricos independientes, pruebas de calibración y justificación del efecto causal de las medidas.

En el formulario se solicita a la Caja una tabla agregada opcional por mercado con número de créditos, saldo y frecuencia histórica de impago con horizonte definido. Si solo hay datos públicos se puede ensayar la interfaz, no estimar con fiabilidad el ahorro en dinero real. Para calibrar el modelo harán falta además observaciones suficientes de exposición, daño, cierre y pagos.

## Cómo reproducirlo

Desde la raíz, `python demo_viru/preparar.py` ajusta la regresión con semilla fija y genera `dist/datos.js`. `python demo_viru/cuaderno.py` empaqueta los mismos datos y la interfaz en el cuaderno y HTML autónomo de la carpeta raíz. `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` sirve la demo en el navegador con los datos guardados.

## Cuándo avanzar a campo

En 48 horas se puede recabar cotización, capacidad de depósito, valor de lotes, horas de traslado, reservas y pedidos confirmados. Un seguimiento de reapertura y compras efectivas a 30 días, y de pagos posteriores, aportaría evidencia de beneficio. Se contrastaría cada recomendación con una regla por distrito y otra por saldo ante el mismo presupuesto. Se registra toda protección pública existente para estimar el beneficio adicional financiado por la Caja. [Protocolo y hoja del piloto](../docs/Viru_piloto_48h.xlsx) · [Concepto de solución](../docs/Concepto_24.md)
