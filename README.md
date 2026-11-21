# Vigía · Inversión preventiva en mercados

**[Abrir la demo privada](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1)** · **[Guía ilustrada (PDF)](docs/Guia_Vigia_Viru.pdf)** · **[Concepto del 24 listo para pegar](docs/Concepto_24.md)**

La Caja tiene **S/ 1 200 y 48 horas**. Puede reservar un almacén en Virú, proteger inventario en el Modelo de Chiclayo o instalar una barrera en José Balta. La pregunta es si conviene elegir otro mercado cuando los comerciantes compran más o un proveedor cubre parte de la medida. La demo compara los tres mercados, cada uno con tres alternativas, y también permite guardar presupuesto.

## Abrir y cerrar la demo sin descargar nada

1. Entra con la cuenta de GitHub invitada al equipo. Si falta, [acepta la invitación](https://github.com/Arturo-GA/vigia-viru/invitations).
2. [Abre tu Codespace](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1). Elige **Create codespace** si es la primera vez, o **Resume** para continuar con el tuyo.
3. Si ves el editor o el README, entra al panel inferior **Puertos / Ports → 8000 → icono del globo (Abrir en el explorador)**. Si el panel está oculto, pulsa **Ctrl + Shift + P** y busca **Ports: Focus on Ports View**. Cada integrante usa su propio puerto privado.
4. Si el entorno venía de la demo anterior y faltan las **cuatro tarjetas**, abre la terminal y ejecuta `git pull --ff-only` seguido de `bash .devcontainer/iniciar.sh`. Abre el enlace privado que imprime y recarga. Si guardaste cambios propios que impiden actualizar, puedes usar un Codespace nuevo de la rama principal.
5. **Al terminar, [abre tus Codespaces](https://github.com/codespaces) → ⋯ → Stop codespace.** Cerrar la pestaña puede dejar el cómputo corriendo hasta la suspensión automática.

Cada cuenta personal GitHub Free incluye **120 horas-núcleo y 15 GB-mes** al mes. Diez minutos en una máquina de dos núcleos consumen veinte minutos-núcleo. La prueba es gratuita dentro del saldo disponible. Si no tienes un método de pago, GitHub bloquea el uso al agotarse la cuota. Detener el entorno corta el cómputo y conserva los archivos, cuyo almacenamiento sigue contando. [Cuotas oficiales](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

## Prueba en tres minutos

Pulsa las cuatro tarjetas de la parte superior. Con los supuestos iniciales, cada tarjeta muestra el mejor plan, el desembolso que corresponde a la Caja y el beneficio estimado a 12 meses antes del costo común de campaña.

| Tarjeta | Plan elegido | Paga la Caja | Beneficio neto esperado |
|---|---|---:|---:|
| Solo prevención | Almacén en Luis Alberto Sánchez, Virú | S/ 1 200 | S/ 150 |
| Más compras | Estantes en el Modelo de Chiclayo | S/ 900 | S/ 525 |
| Aporte del proveedor | Barrera en José Balta | S/ 300 | S/ 480 |
| Ambos efectos | Estantes en el Modelo y barrera en José Balta | S/ 1 200 | S/ 1 005 |

**Cambia un supuesto.** En **Más compras**, abre **Editar compras, aporte y riesgo de esta medida**. Cambia los meses de saldo equivalente de 12 a 3. Los S/ 24 000 de compras adicionales dejan S/ 150 de margen esperado. El beneficio de los estantes baja de S/ 525 a S/ 75 y la Caja vuelve a elegir el almacén de Virú. Pulsa **Restablecer** para volver al caso inicial.

**Prueba el aporte.** En **Aporte del proveedor**, los S/ 1 100 del proveedor reducen de S/ 1 400 a S/ 300 el precio que paga la Caja. Si sustituyes ese aporte por S/ 0 y escribes S/ 1 100 en **Inversión externa adicional**, el banco vuelve a Virú. El gasto externo independiente se muestra como inversión movilizada.

![Demo del comité de inversión preventiva](docs/mesa.png)

## Qué es real y qué se prueba

El INEI registró **107, 910 y 524 puestos en funcionamiento** en 2016 en estos tres mercados. Los dos de Chiclayo aparecen en el plan municipal preventivo. En la demo, los 30 puntos de clientes, las 90 plazas posibles de comerciantes, el clima local, los precios, las compras, la eficacia y los aportes son ilustrativos. Una regresión entrenada con cohortes sintéticas estima el riesgo crediticio a partir de la pérdida de inventario y el cierre. El comité introduce los supuestos comerciales. El optimizador compara planes que caben en el presupuesto y en el plazo. [Fuentes y método](demo_viru/protocolo.md) · [Cartografía](demo_viru/cartografia.md)

- [Concepto editable en Word](docs/Concepto_Viru_RIE01.docx) · [Concepto para el formulario](docs/Concepto_24.md)
- [Guía PDF](docs/Guia_Vigia_Viru.pdf) · [Hoja del piloto y evidencia en 48 horas](docs/Viru_piloto_48h.xlsx)
- Para desarrollo local, desde la raíz ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre `http://127.0.0.1:8000/`. Los recursos del mapa y las imágenes vienen incluidos.

## Mensaje para el grupo

Equipo, imaginen que estamos en el comité de Caja Trujillo. Tenemos S/ 1 200 antes de una inundación. ¿En qué mercado los ponemos? En Virú podemos mover mercadería a un almacén. En Chiclayo, los comerciantes del Modelo podrían comprar más si protegen su inventario y un proveedor de José Balta podría pagar parte de una barrera. Los tres mercados son reales. Los acuerdos y los montos son simulados.

Si les falta, [acepten la invitación](https://github.com/Arturo-GA/vigia-viru/invitations). Luego [abran la demo interactiva](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1). Si aparece el editor, entren a **Puertos → 8000 → 🌐**. Pulsen **Solo prevención**, **Más compras**, **Aporte del proveedor** y **Ambos efectos**. Fíjense en dónde se invierte y cuánto paga la Caja. [Guía PDF](https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf) · [Concepto del 24](https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md)

Codespaces es una computadora que se abre en el navegador. La cuenta personal Free incluye 120 horas-núcleo y 15 GB-mes al mes. Una prueba de diez minutos con dos núcleos usa veinte minutos-núcleo y es gratuita dentro del saldo. **Al terminar, [entren aquí](https://github.com/codespaces) → ⋯ → Stop codespace** para detener el cómputo.
