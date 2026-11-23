// Condiciones del ensayo histórico. Las ofertas, la cartera y las fichas técnicas son simuladas.
globalThis.VIGIA_CHICLAYO_CASO = {
  presupuesto: 1200,
  corte: "2025-04-02T00:00:00-05:00",
  inicio: "2025-04-03T00:00:00-05:00",
  acciones: [
    {mercado: "modelo", medida: "estantes"},
    {mercado: "balta", medida: "barrera"}
  ],
  escenarios: [
    {id: "base", nombre: "Sin aporte", horas: 24, carta: false, fichaBalta: false},
    {id: "carta", nombre: "Solo carta", horas: 24, carta: true, fichaBalta: false},
    {id: "verificada", nombre: "Carta y ficha técnica", horas: 24, carta: true, fichaBalta: true},
    {id: "plazo", nombre: "Quedan 23 horas", horas: 23, carta: true, fichaBalta: true}
  ],
  fuentes: [
    {nombre: "SENAMHI · Ficha nacional del aviso 103", url: "https://www.senamhi.gob.pe/?p=aviso-meteorologico-detalle&a=2025&b=21501&c=00&d=SENA",
      uso: "Emisión el 1 de abril de 2025. Vigencia del 3 de abril a las 00:00 al 4 a las 23:59, hora peruana. El máximo del aviso a escala nacional fue naranja."},
    {nombre: "SENAMHI · Aviso 103, Dirección Zonal 2", url: "https://www.gob.pe/institucion/senamhi/informes-publicaciones/6709709-aviso-meteorologico-n-103-2025-dz2",
      uso: "Publicado el 1 de abril de 2025. Aviso de precipitación para la costa y zona andina de Lambayeque y Cajamarca. El ejercicio selecciona dos mercados de Chiclayo."},
    {nombre: "SENAMHI · Mapa del aviso 103 para el 3 de abril", url: "https://www.senamhi.gob.pe/mapas/mapa-avisos-meteorologicos/index.php?av=103&nl=3&mp=1&fc=2025",
      uso: "Chiclayo y Virú figuran en el mapa. Al cruzar las coordenadas referenciales de ambos mercados de Chiclayo con los polígonos oficiales, los dos caen en Nivel 1 el 3 de abril."},
    {nombre: "SENAMHI · Mapa del aviso 103 para el 4 de abril", url: "https://www.senamhi.gob.pe/mapas/mapa-avisos-meteorologicos/index.php?av=103&nl=3&mp=2&fc=2025",
      uso: "Ambos puntos vuelven a caer en Nivel 1. El 25 % de probabilidad local se eligió para simular cuánto valdría la protección."},
    {nombre: "La Industria · Ingreso de mercadería al Modelo", url: "https://laindustriadechiclayo.pe/noticia/1679428923-se-restablece-ingreso-de-mercaderia-tras-lluvias",
      uso: "Testimonio del 21 de marzo de 2023 sobre abastecimiento y el acceso de la calle Arica. Sustenta una revisión del Modelo. La eficacia de los estantes se simula."},
    {nombre: "RPP · Sector de verduras del Modelo, 3 de abril", url: "https://rpp.pe/peru/lambayeque/area-de-verduras-del-mercado-modelo-de-chiclayo-se-inunda-tras-mas-de-seis-horas-de-lluvias-noticia-1626048",
      uso: "El equipo periodístico documentó la inundación. Un comerciante reportó 32 puestos inundados en su sector. No hay pérdidas crediticias ni eficacia de una medida observadas en este reporte.", posterior: true}
  ]
};
