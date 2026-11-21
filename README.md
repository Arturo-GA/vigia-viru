# Vigía · Cómo probar nuestra propuesta para la Cajathón

Caja Trujillo presta dinero a pequeños negocios. Imagina a una comerciante que vende arroz en un mercado de Virú. Si una inundación moja los sacos que compró para la semana, pierde lo que iba a vender. Le queda menos dinero para comprar otros sacos, volver a abrir y pagar la cuota del préstamo. Proteger esos productos antes de la lluvia puede ayudar tanto a la comerciante como a la Caja.

**Vigía es la demo del equipo para el reto de riesgos climáticos.** Aquí haces de integrante del comité que decide cómo gastar S/ 1 200 en las 48 horas previas a una posible inundación. En Virú se puede alquilar un almacén para mover los productos a tiempo. En el Modelo de Chiclayo se pueden instalar estantes para mantenerlos por encima del agua. En José Balta se puede colocar una barrera en un acceso al mercado. Es posible comparar las tres medidas en cada sede. Los mercados existen. Los préstamos, precios, compras y aportes son ejemplos para ensayar la decisión.

**Si es tu primera visita, abre la demo y compara dos botones.** Sigue estos pasos. La guía PDF contiene el recorrido con imágenes. El concepto es el texto que presentaríamos en la hackathon.

## Abrir y cerrar la demo sin descargar nada

**1. Entra a GitHub con la cuenta invitada.** GitHub guarda la carpeta privada del proyecto, llamada *repositorio*. Si todavía no aceptaste el acceso, abre esta dirección y acepta la invitación. Si ya ves los archivos de Vigía, continúa al paso 2.

https://github.com/Arturo-GA/vigia-viru/invitations

**2. Abre el enlace de la demo.** GitHub ejecuta la aplicación en una computadora que te presta por Internet. Esa computadora se llama *Codespace*. Cada persona del grupo usa la suya desde el navegador.

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

| Qué te muestra GitHub | Qué debes hacer |
|---|---|
| Primera visita a **comite-preventivo** | Pulsa **Create new codespace** y espera a que se abra la aplicación. |
| **Resume codespace**, si **tú ya creaste** una para **comite-preventivo** | Comprueba que muestra **comite-preventivo** y pulsa **Resume this codespace**. Al arrancar, una copia limpia se actualiza desde GitHub. |

**3. Reconoce la pantalla.** Si ya lees **«¿Dónde invertir antes de la lluvia?»**, llegaste a la aplicación. Si ves un editor con archivos o el título **README.md**, estás en la carpeta del proyecto. Abajo, en el panel que tiene pestañas como **Terminal**, abre **Puertos** o **Ports**. Busca la fila **8000** y pulsa el **globo 🌐** de esa fila (**Abrir en el explorador / Open in Browser**). El 8000 es el número que identifica a Vigía dentro de tu computadora virtual. El enlace de la demo del paso 2 sirve a todo el equipo. La dirección que se abre con el globo es personal.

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

## Qué probar y cómo leer el resultado

Deja el presupuesto y el plazo iniciales. Las tarjetas de la parte superior cambian las condiciones que compara el comité. Debajo, **Plan recomendado** muestra qué haría la Caja si esas condiciones se cumplieran.

1. Pulsa **Solo prevención**. La Caja elegiría el almacén de Luis Alberto Sánchez, en Virú. Espera evitar S/ 1 350 de pérdidas en préstamos y pagaría S/ 1 200 por mover y guardar la mercadería. **S/ 150 netos** es la diferencia a su favor.
2. Pulsa **Aporte del proveedor**. En José Balta, una barrera cuesta S/ 1 400. Si una empresa que trabaja con el mercado aporta S/ 1 100 al precio, la Caja pagaría los S/ 300 restantes. Cambia el plan porque evitar S/ 780 de pérdidas gastando S/ 300 le dejaría **S/ 480 netos**. Para pasar del ejemplo al piloto habría que comprobar el aporte y sus condiciones por escrito.
3. Pulsa **Más compras**. Si los comerciantes del Modelo protegen el inventario con estantes, podrían hacer pedidos más grandes. La Caja podría ganar un margen si financia parte de ese pedido. El ejemplo supone S/ 600 de margen por el crédito adicional. Con S/ 825 de pérdidas evitadas y S/ 900 por los estantes, el beneficio esperado sería **S/ 525**.
4. Pulsa **Ambos efectos**. Con el mismo presupuesto caben los estantes del Modelo y la barrera de José Balta. La Caja desembolsaría **S/ 1 200** entre las dos sedes y obtendría **S/ 1 005 de beneficio esperado** en doce meses, antes del gasto común de organizar una campaña. Pulsa **Restablecer** para empezar de nuevo.

![La aplicación con las cuatro tarjetas y el plan recomendado](docs/mesa.png)

**Para explorar el mapa**, pulsa un mercado y después un punto verde. Cada punto representa un cliente ficticio. En **Las cuentas de la medida** puedes ver por separado la pérdida que se evitaría en los préstamos, cuánto pone el proveedor y cuánta mercadería conservarían los comerciantes. Si eliges un mercado en el mapa, puedes examinar una alternativa aunque el comité haya recomendado otra.

**Dónde interviene la IA.** Un modelo entrenado con ejemplos simulados estima cómo podría cambiar la probabilidad de impago si se malogra parte de la mercadería o el negocio cierra varios días. Un cálculo posterior compara las combinaciones que caben en el presupuesto y el plazo. Antes de invertir, la Caja tendría que verificar la exposición, las compras adicionales, la capacidad de las medidas y el aporte real del proveedor.

## Material para el equipo

**Prueba con una carta.** En **Evidencia → Probar una oferta del proveedor de José Balta**, una carta sin firma aporta S/ 0. Elige la firmada y vigente, lee sus condiciones y marca la casilla de cotejo. Con los recursos iniciales, el comité pasa del almacén de Virú a la barrera de José Balta. Cambia a la carta vencida y observa qué gasto vuelve a convenir. El ejercicio usa documentos ficticios precargados y recalcula al instante.

**Qué implementaríamos en campo.** Una actualización de un aviso oficial abriría un expediente por mercado y episodio. La agencia comprobaría exposición y precios. Un agente documental con modelo de lenguaje (LLM) se probaría únicamente para leer cartas o cotizaciones en formatos distintos, mostrando la cita de respaldo. Los cálculos en soles y el control de vigencia usan reglas. Extenderíamos las series de lluvia a varias cuencas si aportan suficiente anticipación para ejecutar una medida. El concepto incluye cómo medir esa mejora y el costo de operarla.

**Guía PDF.** Para entender el problema, abrir la aplicación y leer la pantalla paso a paso.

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
Hola, equipo. Para el reto de riesgos climáticos de la Cajathón armamos Vigía. La guía cuenta el caso ficticio de Rosa, una comerciante de Virú. Rosa compra sacos de arroz con un préstamo de Caja Trujillo y paga las cuotas con lo que vende. Si una inundación moja los sacos, pierde la mercadería, pero la cuota sigue pendiente. ¿Qué podría hacer la Caja antes de que llegue el agua?

Eso es lo que les propongo probar. La demo les da S/ 1 200 y 48 horas para decidir entre guardar mercadería en Virú, elevarla en estantes en el Modelo de Chiclayo o colocar una barrera en José Balta. Los mercados son reales y las cifras son simuladas.

1. El proyecto está guardado en una carpeta privada de GitHub. Entren con la cuenta que recibió la invitación. Si aún les falta aceptarla, usen este enlace:
https://github.com/Arturo-GA/vigia-viru/invitations

2. Para probar la demo, abran:
https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1
GitHub les presta una computadora en el navegador, llamada Codespace. Cada uno tiene la suya y puede usarla sin instalar nada.
• Primera vez en prevención: pulsen «Create new codespace».
• Si ya crearon una para «comite-preventivo»: pulsen «Resume this codespace». Una copia limpia se actualiza al arrancar.

3. Si ven archivos o un documento llamado README, busquen «Puertos» (Ports) abajo. En la fila 8000, pulsen el globo 🌐. Cuando lean «¿Dónde invertir antes de la lluvia?», ya están en la demo.

4. En Evidencia pueden probar la carta de José Balta con y sin firma. Para comparar los escenarios generales, pulsen «Solo prevención» y luego «Aporte del proveedor». Miren cómo cambia el mercado elegido cuando una empresa ofrece S/ 1 100 para una barrera de S/ 1 400. Después prueben «Más compras»: ¿qué pasa si los comerciantes hacen pedidos más grandes al saber que pueden protegerlos?

La prueba es gratis dentro de la cuota personal de GitHub Free: 120 horas-núcleo y 15 GB-mes de almacenamiento al mes. Con dos núcleos, el saldo completo equivale a 60 horas de uso. AL TERMINAR, apaguen su computadora aquí:
https://github.com/codespaces
Busquen vigia-viru → tres puntos ⋯ → Stop codespace. Si solo cierran la pestaña, puede seguir encendida.

Guía con imágenes para seguir la prueba:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf

Texto de la propuesta para la hackathon:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
```
