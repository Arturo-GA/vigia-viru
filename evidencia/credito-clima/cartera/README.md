# ¿Cambiaron los saldos de la Caja tras un daño vial?

Las oficinas de las provincias con incidentes mantuvieron sus depósitos prácticamente estables entre el mes previo y el tercer mes posterior. Sus pares crecieron más, aunque el crecimiento de sus depósitos ya difería antes del episodio. Los saldos de crédito evolucionaron de forma semejante. Este contraste no permite calcular una pérdida bancaria atribuible a los daños viales.

| Saldo | Crecimiento antes, t−3 a t−1. Diferencia entre zonas | Crecimiento del mes del incidente. Diferencia entre zonas | Crecimiento entre t−1 y t+3 en zona con incidente / en su par | Diferencia a t+3 e intervalo orientativo del 95 % |
|---|---:|---:|---:|---:|
| Depósitos | −2,96 puntos | +1,26 puntos | +0,35 % / +4,30 % | −3,96 puntos [−7,97; +0,31] |
| Créditos | −0,64 puntos | −0,04 puntos | +2,02 % / +2,21 % | −0,19 puntos [−1,86; +2,18] |

Una provincia entra por primera vez en un episodio cuando el registro consigna daño vial asociado a lluvia, inundación o huaico tras al menos dos meses seguidos sin registro. Se consideraron los meses de enero a abril de 2012–2023 en ocho departamentos. Los saldos nominales se asignan según la oficina que los registra. La información disponible no identifica la ubicación de cada negocio ni sus ventas, pérdidas, cuotas impagas o decisiones de inversión.

De 219 inicios con oficina de la Caja, 204 tuvieron saldos positivos completos y el mismo número de oficinas durante siete meses. En 48 casos encontramos una provincia comparable en el mismo departamento y mes con igual número de oficinas y saldos previos de depósitos **y** créditos entre la mitad y el doble. Seleccionamos el par disponible más cercano en ambos saldos sin reutilizar controles en el mismo mes. Los controles no registraron incidencias entre dos meses antes y tres meses después. Esta última condición solo se puede verificar retrospectivamente. Seis departamentos y once campañas aportaron al contraste. En 2017 no hubo pares y en 2023 solo hubo uno.

Los intervalos remuestrean campañas completas 10.000 veces y corresponden a los 48 episodios emparejados. Al ampliar la comparación a 919 observaciones provincia-mes de 43 provincias, con todas las oficinas estables e indicadores de provincia y fecha, la diferencia en el crecimiento a t+3 pasó a +1,53 puntos en depósitos [−10,34; +13,39] y +1,31 en créditos [−0,14; +2,76]. Los intervalos de este segundo contraste agrupan por provincia. El signo depende de la cobertura y el comparador. [Pares](pares.csv) · [Resultados emparejados](resumen.csv) · [Resultados del panel ampliado](efectos_fijos.csv)

Para reproducir desde esta carpeta, se requiere Python con NumPy, pandas y SciPy. El extracto se limita a los ocho departamentos de análisis y los meses necesarios para las ventanas. [Ejemplo de publicación mensual de la SBS](https://intranet2.sbs.gob.pe/estadistica/financiera/2012/Enero/C-1234-en2012.XLS) · [Construcción de los indicadores de daño vial](../territorio/README.md)

```sh
python comparar.py saldos_provinciales.csv.gz ../territorio/panel_territorial.csv.gz
```
