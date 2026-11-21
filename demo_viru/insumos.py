"""Escenarios ficticios. Nombres y puestos históricos del CENAMA 2016."""
# id, mercado, localidad, puestos activos 2016, longitud, latitud, participantes,
# clientes, saldo expuesto, stock a costo, probabilidad 7 días, PD base, merma, cierre.
MERCADOS = [
    ("las", "Luis Alberto Sánchez", "Puente Virú", 107, -78.779287, -8.423611, 20, 15, 180000, 30000, .30, .04, .50, 2),
    ("modelo", "Modelo de Chiclayo", "Chiclayo", 910, -79.839083, -6.765947, 40, 8, 150000, 56000, .25, .04, .40, 2),
    ("balta", "José Balta", "Chiclayo", 524, -79.832181, -6.763977, 30, 7, 130000, 45000, .25, .05, .45, 2),
]
# Precio total, merma con protección, días de cierre si ocurre el impacto.
MEDIDAS = {
    "las": {"almacen": (1200, .25, 1), "estantes": (600, .39, 2), "barrera": (2600, .24, 1.2)},
    "modelo": {"almacen": (1800, .23, 1.1), "estantes": (900, .15, 1.6), "barrera": (1900, .21, .9)},
    "balta": {"almacen": (1700, .20, 1), "estantes": (850, .30, 1.8), "barrera": (1400, .20, 1.2)},
}
# Compras atribuibles, aporte al precio e inversión privada adicional de terceros.
# Se activan según el escenario, siempre por medida; el importe fuera del precio
# solo se registra como movilización de capital.
EFECTOS = {
    ("modelo", "estantes"): (24000, 0, 0),
    ("balta", "barrera"): (0, 1100, 0),
}
NOMBRES = {"almacen": "Almacén compartido", "estantes": "Elevación de stock", "barrera": "Barrera modular"}
