# Vigía Virú

Mesa de atención para un asesor de microfinanzas durante una interrupción climática. Se puede seleccionar un negocio, revisar sus días de inventario y el cruce declarado del puente, registrar una atención y comparar cuántos casos urgentes se resuelven antes de su plazo. El corredor y el aviso son históricos. Los 30 negocios y sus desenlaces son simulados.

**[Abrir en GitHub Codespaces](https://codespaces.new/Arturo-GA/vigia-viru)** con una cuenta que tenga acceso al repositorio y Codespaces habilitado. Al crear el entorno, la demo arranca en el puerto 8000. Si la vista previa no se abre sola, selecciona **Ports → 8000 → Open in Browser**. Conserva la visibilidad privada del puerto. [Guía de GitHub Codespaces](https://docs.github.com/en/codespaces/quickstart)

![Mesa de atención de Vigía Virú, con la cola de negocios y la explicación que ve el asesor](docs/mesa.png)

## Probar el turno

1. En **Mesa de atención**, selecciona un negocio y registra una gestión de seis minutos.
2. En **Ensayo comparativo**, contrasta la alerta distrital, el inventario y la IA con el mismo tiempo. Revisa los identificadores y los casos omitidos.
3. En **Impacto y escala**, cambia el margen del comerciante, los costos de la Caja o la cobertura regional para ver cómo cambia el resultado.

En el turno de 60 minutos, la alerta y el inventario atendieron a tiempo a **1 de 4** negocios urgentes cada uno. La regresión logística atendió a **2 de 4**. En otras 500 cohortes sintéticas, las medias fueron 0,82, 1,42 y 1,59, respectivamente. La validación con comerciantes reales sigue pendiente.

## Ejecutar en tu equipo

Con Python 3.10 o posterior, desde la raíz del clon:

```shell
python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist
```

Abre [la mesa de atención en tu navegador](http://127.0.0.1:8000/). La demo funciona sin claves de API y guarda el turno manual en el navegador.

## Reproducir los resultados

```shell
python prueba_viru/ensayo.py
python demo_viru/preparar.py
```

El primer comando reconstruye el ensayo original de priorización. El segundo entrena el clasificador con 1.000 cohortes independientes, añade los plazos ficticios del turno y genera los datos de la demo. Ambos usan la biblioteca estándar de Python y las fuentes incluidas.

- [Protocolo de atención a tiempo](demo_viru/protocolo.md)
- [Análisis original de rutas y abastecimiento](prueba_viru/README.md)
- [Los 30 negocios simulados](prueba_viru/resultados/negocios_30.csv)
- [Fuentes, enlaces de origen y huellas SHA-256](prueba_viru/datos/fuentes.csv)
- [Concepto del desafío y presupuesto del piloto](docs/)
