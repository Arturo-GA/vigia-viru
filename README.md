# Vigía · Cómo probar nuestra propuesta para la Cajathón

Caja Trujillo presta dinero a pequeños negocios. Imagina a una comerciante que vende arroz en un mercado de Virú. Si una inundación moja los sacos que compró para la semana, pierde lo que iba a vender. Le queda menos dinero para comprar otros sacos, volver a abrir y pagar la cuota del préstamo. Proteger esos productos antes de la lluvia puede ayudar tanto a la comerciante como a la Caja.

**Vigía ayuda al comité de Riesgos de Caja Trujillo a decidir qué gasto preventivo financiar antes de la lluvia.** En la primera pantalla reconstruimos un aviso real de Chiclayo. Tienes S/ 1 200 y dos expedientes. Los estantes del Modelo protegen mercadería en el mercado que concentra más dinero prestado. Una barrera en José Balta podría costarle menos a la Caja si llega un aporte. También puedes guardar el dinero. Los saldos, costos, cartas y efectos son simulados.

**Para ver la decisión ahora**, abre la tabla de los cuatro escenarios directamente en GitHub. Para cambiar las condiciones, usa la demo en Codespaces. El Excel contiene las fórmulas editables.

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Prueba_Chiclayo.md

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Comparacion_Chiclayo.xlsx

## Abrir y cerrar la demo sin descargar nada

**1. Entra a GitHub con la cuenta invitada.** GitHub guarda la carpeta privada del proyecto, llamada *repositorio*. Si todavía no aceptaste el acceso, abre esta dirección y acepta la invitación. Si ya ves los archivos de Vigía, continúa al paso 2.

https://github.com/Arturo-GA/vigia-viru/invitations

**2. Abre el enlace de la demo.** GitHub ejecuta la aplicación en una computadora que te presta por Internet. Esa computadora se llama *Codespace*. Cada persona del grupo usa la suya desde el navegador.

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

| Qué te muestra GitHub | Qué debes hacer |
|---|---|
| Primera visita a **comite-preventivo** | Pulsa **Create new codespace** y espera a que se abra la aplicación. |
| **Resume codespace**, si **tú ya creaste** una para **comite-preventivo** | Comprueba que muestra **comite-preventivo** y pulsa **Resume this codespace**. Al arrancar, una copia limpia se actualiza desde GitHub. |

**3. Reconoce la pantalla.** Busca **«¿Dónde actuar en Chiclayo antes de la lluvia?»**. Puedes cambiar el escenario ahí. Si aparece el editor con el archivo README, abre **Puertos / Ports** en el panel inferior y pulsa el globo de la fila **8000** para abrir la aplicación en el navegador. La dirección que aparece al pulsar el globo pertenece a tu sesión. El enlace del paso 2 sirve para todo el equipo.

**4. Al terminar, detén la computadora.** Abre la siguiente dirección, localiza **vigia-viru**, pulsa los **tres puntos ⋯** junto al nombre del entorno y elige **Stop codespace**. Si te aparece como detenido, ya terminaste. Cerrar la pestaña puede dejar el cómputo en marcha hasta la suspensión automática.

https://github.com/codespaces

**Cuánto cuesta.** En GitHub Free personal se incluyen **120 horas-núcleo de cómputo y 15 GB-mes de almacenamiento al mes**. Una máquina de dos núcleos usa dos horas-núcleo por cada hora encendida. Con toda la cuota disponible, eso equivale a 60 horas de uso. Una prueba de 10 minutos consume 20 minutos-núcleo y es gratuita dentro del saldo. Detener el Codespace corta el consumo de cómputo. Los archivos siguen ocupando almacenamiento mientras se conserve el entorno. Si la cuenta no tiene método de pago válido, GitHub bloquea el uso cuando se agota la cuota.

https://docs.github.com/en/billing/concepts/product-billing/github-codespaces

<details>
<summary>Veo los archivos pero no encuentro la aplicación, o me aparece una versión anterior</summary>

- **No encuentro Puertos.** En el editor, pulsa **Ctrl + Shift + P** (en Mac, **Cmd + Shift + P**), busca **Ports: Focus on Ports View** y abre esa opción. Si todavía está preparando el entorno, espera a que termine.
- **El puerto 8000 sigue sin aparecer.** Abre **Terminal → New Terminal / Nueva terminal**, escribe `bash .devcontainer/iniciar.sh` y pulsa Enter. Abre el enlace privado que aparece al final.
- **Estoy retomando una sesión y quiero la revisión más reciente.** En la terminal de la rama **comite-preventivo**, ejecuta `git pull --ff-only` y recarga la pestaña de la aplicación. Si tienes cambios propios que impiden actualizarla, consérvalos y usa **Create a new one** en el enlace del paso 2.
- **GitHub muestra 404 o pide iniciar sesión.** Comprueba que estás usando la cuenta invitada y que ya aceptaste la invitación al repositorio.

</details>

## La prueba de Chiclayo

Elige **Sin aporte**, **Solo carta**, **Carta y ficha técnica** y **Quedan 23 horas**. Observa el mercado, los soles que desembolsaría la Caja y el motivo de cada descarte. Una carta por sí sola deja pendiente la instalación de la barrera. Con la ficha cotejada y 24 horas completas, financiarla dejaría S/ 480 netos en el ejercicio. Al perder una hora, deja de llegar a tiempo. Excel completo y Vigía llegan al mismo resultado.

## El simulador general de tres mercados

Pulsa **Abrir el simulador general** para explorar Virú, Modelo y José Balta. Este segundo ejercicio dispone de 48 horas y admite varias medidas a la vez. Las tarjetas superiores cambian las condiciones de campaña. Debajo, **Plan recomendado** muestra el resultado.

1. Pulsa **Solo prevención**. La Caja elegiría el almacén de Luis Alberto Sánchez, en Virú. Espera evitar S/ 1 350 de pérdidas en préstamos y pagaría S/ 1 200 por mover y guardar la mercadería. **S/ 150 netos** es la diferencia a su favor.
2. Pulsa **Aporte del proveedor**. En José Balta, una barrera cuesta S/ 1 400. Si una empresa que trabaja con el mercado aporta S/ 1 100 al precio, la Caja pagaría los S/ 300 restantes. Cambia el plan porque evitar S/ 780 de pérdidas gastando S/ 300 le dejaría **S/ 480 netos**. Para pasar del ejemplo al piloto habría que comprobar el aporte y sus condiciones por escrito.
3. Pulsa **Más compras**. Si los comerciantes del Modelo protegen el inventario con estantes, podrían hacer pedidos más grandes. La Caja podría ganar un margen si financia parte de ese pedido. El ejemplo supone S/ 600 de margen por el crédito adicional. Con S/ 825 de pérdidas evitadas y S/ 900 por los estantes, el beneficio esperado sería **S/ 525**.
4. Pulsa **Ambos efectos**. Con el mismo presupuesto caben los estantes del Modelo y la barrera de José Balta. La Caja desembolsaría **S/ 1 200** entre las dos sedes y obtendría **S/ 1 005 de beneficio esperado** en doce meses, antes del gasto común de organizar una campaña. Pulsa **Restablecer** para empezar de nuevo.

![La aplicación con las cuatro tarjetas y el plan recomendado](docs/mesa.png)

**Para explorar el mapa**, pulsa un mercado y después un punto verde. Cada punto representa un cliente ficticio. En **Las cuentas de la medida** puedes ver por separado la pérdida que se evitaría en los préstamos, cuánto pone el proveedor y cuánta mercadería conservarían los comerciantes. Si eliges un mercado en el mapa, puedes examinar una alternativa aunque el comité haya recomendado otra.

**Dónde interviene la IA.** Un modelo entrenado con ejemplos simulados estima cómo podría cambiar la probabilidad de impago si se malogra parte de la mercadería o el negocio cierra varios días. Un cálculo posterior compara las combinaciones que caben en el presupuesto y el plazo. Antes de invertir, la Caja tendría que verificar la exposición, las compras adicionales, la capacidad de las medidas y el aporte real del proveedor.

## Material para el equipo

**Prueba con una carta.** En **Evidencia → Probar una oferta del proveedor de José Balta**, una carta sin firma aporta S/ 0. Elige la firmada y vigente, lee sus condiciones y marca la casilla de cotejo. Con los recursos iniciales, el comité pasa del almacén de Virú a la barrera de José Balta. Cambia a la carta vencida y observa qué gasto vuelve a convenir. El ejercicio usa documentos ficticios precargados y recalcula al instante.

**Qué desarrollaríamos en la presencial.** Cargar un aviso y una cartera agregada nuevos, incorporar sus actualizaciones, cotejar cotizaciones y exportar una decisión auditable. Mediremos aciertos y tiempo con dos revisores frente a Excel completo. El concepto distingue este desarrollo de la validación posterior en mercados reales.

**Guía PDF del simulador general.** Explica la campaña en tres mercados, el mapa y las medidas. Para la comparación de Chiclayo usa la prueba al inicio de esta página.

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf

**Concepto del 24.** Para leer la propuesta organizada según las preguntas de la hackathon. También está en Word.

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_Viru_RIE01.docx

**Hoja del piloto.** Para revisar las tres medidas destacadas, cambiar supuestos y registrar las cotizaciones, pedidos y aportes que habría que comprobar con comerciantes y proveedores.

https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Viru_piloto_48h.xlsx

**Método y cartografía.** El cálculo de los préstamos y las fuentes del mapa están en [el protocolo](demo_viru/protocolo.md) y [los créditos del mapa](demo_viru/cartografia.md). Quienes desarrollen la aplicación pueden iniciarla desde la raíz con `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abrir `http://127.0.0.1:8000/`.

## Mensaje para el grupo

Usa el botón de copiar del bloque para conservar las direcciones completas.

```text
Hola, equipo. Estamos preparando el reto de riesgos climáticos de Caja Trujillo. Cuando se inunda un puesto, el comerciante puede perder lo que compró para vender y quedarse sin dinero para reponerlo o pagar su préstamo. Nuestra propuesta ayuda a la Caja a decidir qué protección vale la pena financiar mientras todavía hay tiempo.

Para probarla, van a decidir qué hacer con S/ 1 200 ante un aviso real de lluvias en Chiclayo. Se proponen estantes en el Mercado Modelo y una barrera en José Balta. Verán cuándo conviene gastar, buscar que un proveedor participe o guardar el dinero. Los préstamos, precios y aportes son simulados. Pueden mirar las cuatro decisiones aquí:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Prueba_Chiclayo.md

1. El proyecto está guardado en una carpeta privada de GitHub. Entren con la cuenta que recibió la invitación. Si aún les falta aceptarla, usen este enlace:
https://github.com/Arturo-GA/vigia-viru/invitations

2. Para probar la demo, abran:
https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1
GitHub les presta una computadora en el navegador, llamada Codespace. Cada uno tiene la suya y puede usarla sin instalar nada.
• Primera vez en prevención: pulsen «Create new codespace».
• Si ya crearon una para «comite-preventivo»: pulsen «Resume this codespace». Una copia limpia se actualiza al arrancar.

3. Si ven archivos o un documento llamado README, busquen «Puertos» (Ports) abajo. En la fila 8000, pulsen el globo. La primera pantalla dice «¿Dónde actuar en Chiclayo antes de la lluvia?».

4. Cambien «Sin aporte» por «Solo carta», después por «Carta y ficha técnica» y finalmente por «Quedan 23 horas». Fíjense cuándo alcanza la documentación, cuánto pagaría la Caja y qué pasa al perder una hora. Pueden revisar las cuentas en el Excel:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Comparacion_Chiclayo.xlsx

La prueba es gratis dentro de la cuota personal de GitHub Free: 120 horas-núcleo y 15 GB-mes de almacenamiento al mes. Con dos núcleos, el saldo completo equivale a 60 horas de uso. AL TERMINAR, apaguen su computadora aquí:
https://github.com/codespaces
Busquen vigia-viru → tres puntos ⋯ → Stop codespace. Si solo cierran la pestaña, puede seguir encendida.

Guía con imágenes del simulador general de tres mercados:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf

Texto de la propuesta para la hackathon:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
```
