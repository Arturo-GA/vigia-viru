"""Escenarios declarados. Ningún registro de este archivo corresponde a un cliente."""
# id, nombre, sector, puestos censados en 2016, lon, lat, participantes, clientes,
# saldo agregado, existencias a costo, probabilidad del impacto local en 7 días,
# PD anual base, fracción de daño y días de cierre si ocurre ese impacto.
MERCADOS = [
    ("las", "Luis Alberto Sánchez", "Puente Virú", 107, -78.779287, -8.423611, 20, 15, 180000, 30000, .30, .04, .50, 2),
    ("modelo", "Modelo de Virú", "Virú", 130, -78.753465, -8.413970, 12, 6, 96000, 18000, .24, .04, .34, 1.5),
    ("chao", "Central de Chao", "Chao", 180, -78.6776218, -8.5405770, 16, 9, 144000, 24000, .28, .05, .48, 2),
]
# Costo, fracción del stock dañada con la medida y días de cierre en el evento.
MEDIDAS = {
    "las": {"almacen": (1200, .25, 1), "estantes": (600, .39, 2), "barrera": (2600, .24, 1.2)},
    "modelo": {"almacen": (1100, .19, .7), "estantes": (320, .14, 1.3), "barrera": (1600, .16, .9)},
    "chao": {"almacen": (1500, .20, .9), "estantes": (700, .34, 1.9), "barrera": (1000, .20, 1.2)},
}
NOMBRES = {"almacen": "Almacén compartido", "estantes": "Elevación de stock", "barrera": "Barrera modular"}
