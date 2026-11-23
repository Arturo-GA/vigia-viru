# Vigía | Decisiones de inversión ante inundaciones

**RIE-01 · Microfinanzas resilientes al clima · Cajathón 2026**

## Decisión actual del comité de crédito

Los comités de Caja Trujillo ajustan los montos que financian cuando aumenta el riesgo agrícola. Comparamos qué préstamos MYPE elegirían con el mismo capital un sistema de puntaje convencional y un modelo de árboles durante el episodio de Yaku. El expediente publica las comparaciones con y sin clima, el seguimiento de los mismos créditos a distintos umbrales de atraso y lo que falta para medir la recuperación neta.

https://github.com/Arturo-GA/vigia-viru/tree/main/evidencia/comite-yaku

## Investigación cerrada en Sechura

La cosecha y la saturación de las plantas están documentadas. Los registros encontrados no permiten calcular las ventas adicionales atribuibles a la IA durante la emergencia de marzo de 2023. Descartamos usar esa promesa en el pitch. También probamos si el modelo ayuda a elegir cuándo pedir una verificación del fondo marino antes de financiar una siembra. En las 12 semanas evaluadas tras entrenar hasta 2017, tanto el modelo como las dos reglas identificaron condiciones adversas en 10 visitas. El expediente contiene las fuentes y las decisiones semanales.

https://github.com/Arturo-GA/vigia-viru/tree/main/evidencia/sechura-lotes-y-siembra

## Cuando el aviso ya llegó

En Sechura, el gremio conocía el peligro y los maricultores adelantaron la cosecha. Las plantas quedaron sin capacidad para recibir todo el producto. En Juliaca hubo comerciantes que levantaron la mercadería y aun así perdieron existencias. El equipo reconstruyó qué podía saber una Caja antes del daño y comparó una lectura de IA con una regla para comprometer fondos.

https://github.com/Arturo-GA/vigia-viru/tree/main/evidencia/aviso-y-mercaderia

## Qué encontró la prueba con datos de Caja Trujillo

Con los saldos de mora reales de la SBS probamos a qué cartera dedicar una revisión preventiva, microempresas o pequeñas empresas. En 81 fechas, revisar la cartera de mayor tamaño detectó los 41 meses en que alguna cartera aumentó sus atrasos en al menos S/3 millones. El modelo con variables financieras y climáticas identificó 38. Para esa decisión, elegiría la regla de mayor saldo. El expediente contiene la comparación por mes, los supuestos y los datos descargados.

https://github.com/Arturo-GA/vigia-viru/tree/main/evidencia/revision-mype

El expediente anterior conserva el caso de Cutervo y los ensayos sobre crédito y proveedores como antecedentes de investigación.

https://github.com/Arturo-GA/vigia-viru/tree/main/evidencia/credito-clima

## Demostración anterior de abastecimiento

Dos proveedores pueden ofrecer camiones distintos y depender de la misma carretera. Dos contratos también pueden prometer el mismo espacio de almacén. Vigía ayuda a Riesgos a probar esas alternativas **antes de la temporada de lluvias** e identificar qué reserva tendría sentido evaluar con la agencia y el operador del mercado. En la demo tú eliges el presupuesto y las reservas para un grupo de 24 comercios simulados.

**Abrir la demo privada en el navegador**

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

## Probarla en tres minutos

1. En **Antes de las lluvias**, elige medidas con el presupuesto disponible y compara tu plan con la combinación que deja más comercios con una alternativa en el peor de los tres escenarios.
2. Cambia de un cierre aislado a cuatro cortes y retira la confirmación del almacén. Comprueba qué promesa se cae por falta de capacidad o porque también está interrumpida la vía de respaldo.
3. En **Durante los cortes**, selecciona el boletín de 2017 o de 2023. Tienes tres verificaciones de 12 minutos. Lee las rutas y los plazos de los ocho grupos de seis mercados, elige un orden y revela la comparación. Puedes acceder directamente a esta vista añadiendo `/multicorte.html#prueba` al dominio de tu puerto privado.

**Qué ocurrió en la prueba.** Cada uno de dos analistas simulados con IA llegó al mismo resultado óptimo que Vigía en ambos episodios. La prueba justificó cambiar el foco hacia preparar alternativas físicamente independientes antes del desastre. Los boletines y las sedes de los mercados son reales. Las relaciones con proveedores, los clientes, los pedidos, los costos y los acuerdos de respaldo son supuestos. El contador mide cuántos negocios del ejercicio conservan una opción. El piloto tendría que verificar pedidos efectivamente atendidos, pérdidas y costo para la Caja. [Ensayo, fuentes y resultados](docs/Ensayo_multicorte.md)

## Entrar y detener Codespaces

Cada integrante inicia sesión con la cuenta invitada y abre su propia computadora privada en el navegador. La primera vez, acepta la invitación y pulsa **Create new codespace** en el enlace de la demo. Si ya creaste uno en la rama **comite-preventivo**, pulsa **Resume this codespace**. Si ves el editor, abre **Puertos / Ports → 8000 → icono del globo**. Ese enlace es personal.

Invitación al repositorio: https://github.com/Arturo-GA/vigia-viru/invitations

GitHub Free personal incluye **120 horas-núcleo y 15 GB-mes de almacenamiento por mes**. Una prueba de diez minutos en una máquina de dos núcleos consume veinte minutos-núcleo y entra en la cuota si tienes saldo disponible. **Al terminar**, entra a https://github.com/codespaces y pulsa **⋯ → Stop codespace** junto a *vigia-viru*. Cerrar la pestaña puede dejar el cómputo activo. Detener el entorno corta el cómputo y conservas los archivos, que siguen ocupando almacenamiento. [Condiciones de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

<details>
<summary>Si aparece una pantalla de la versión anterior</summary>

En un Codespace limpio y ya abierto en **comite-preventivo**, ejecuta `git pull --ff-only` y `bash .devcontainer/iniciar.sh` en la terminal. Abre de nuevo el globo del puerto **8000** y recarga la pestaña. Si conservas trabajo propio, usa **Create a new one** desde el enlace de la demo. El cuaderno **Prevencion_Mercados.ipynb** contiene la versión del prototipo guardada en tu copia.

</details>

## Material del equipo

Para probar la decisión con **dos proveedores reales**, una persona del equipo puede abrir directamente la [ficha de compras de Piura](docs/Caso_de_compras_Piura.md) y anotar qué financiaría. La [comparación de las dos revisiones](docs/Resultado_compras_Piura.md) revela el resultado y las condiciones que cambiarían la inversión.

- **Concepto actualizado para compartir.** La decisión de la Caja y qué desarrollaría el equipo en la presencial. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
- **Defensa en PDF.** Guion de presentación del nuevo enfoque de reservas ante cortes simultáneos. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Defensa_Vigia.pdf
- **Ensayo de cuatro cortes simultáneos.** Datos reales y simulados, método de comparación y resultados. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Ensayo_multicorte.md

### Antecedentes

La [revisión del primer expediente](docs/Preparar_la_final.md) documenta la etapa de priorización con un solo corte. Puedes reproducirla en `/un-corte.html` dentro del puerto privado. El [ensayo histórico de Chiclayo](docs/Prueba_Chiclayo.md) y la [guía financiera anterior](docs/Guia_Vigia_Viru.pdf) documentan el simulador de barreras y estantes, disponible en `/prueba-chiclayo.html` y `/general.html`.

### Desarrollo local

Desde la raíz, ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre `http://127.0.0.1:8000/`. Para actualizar el cuaderno con los mismos archivos de la demo, usa `python demo_viru/cuaderno.py`.
