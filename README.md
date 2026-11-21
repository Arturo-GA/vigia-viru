# Vigía Virú · Comité de prevención

**[Abrir la demo interactiva en mi Codespace privado](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1)** · [Guía ilustrada del proyecto (PDF)](docs/Guia_Vigia_Viru.pdf) · [Concepto listo para el formulario](docs/Concepto_24.md)

El comité de Riesgos tiene 48 horas y S/ 1 200 para proteger capital de trabajo ante una posible inundación. ¿Conviene mover mercadería del mercado Luis Alberto Sánchez, elevar inventario en el Modelo de Virú o instalar una barrera en Chao? El mapa permite explorar 30 negocios ficticios. Cambia probabilidad, presupuesto y plazo para comprobar cuándo conviene intervenir y cuándo conviene reservar el dinero.

## Abrir y cerrar la demo sin descargar nada

1. Entra con tu cuenta de GitHub. Si aún tienes la invitación pendiente, [acéptala aquí](https://github.com/Arturo-GA/vigia-viru/invitations).
2. [Inicia tu entorno privado](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1). Elige **Create codespace** la primera vez o **Resume** para retomarlo. Espera a que arranque el servidor.
3. Si ves el editor o el README, abajo abre **Puertos / Ports → 8000 → icono de globo (Abrir en el explorador)**. Si no ves ese panel, presiona **Ctrl + Shift + P**, escribe **Ports: Focus on Ports View** y elige el comando. Cada integrante abre su propio puerto privado.
4. **¿Tu entorno todavía muestra la versión de llamadas?** En la terminal ejecuta `git pull --ff-only` y luego `bash .devcontainer/iniciar.sh`. Ese comando imprime el enlace privado de tu demo. Recarga la pestaña del puerto. Si trabajabas en cambios propios, usa un Codespace nuevo desde main.
5. **Al terminar, [abre tus Codespaces](https://github.com/codespaces) → ⋯ → Stop codespace.** Así detienes el cómputo de inmediato. Cerrar la pestaña puede dejarlo encendido hasta el tiempo de inactividad.

Cada cuenta personal GitHub Free dispone de **120 horas-núcleo y 15 GB-mes** incluidos al mes. Diez minutos en una máquina de dos núcleos consumen veinte minutos-núcleo. Se puede probar dentro del saldo gratuito. Sin método de pago, GitHub bloquea el uso al agotarse la cuota. Al detener el entorno se conserva el almacenamiento hasta eliminarlo. [Cuotas y facturación de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

## Prueba en tres minutos

| Acción | Qué observar |
|---|---|
| Abre el estado inicial | El plan asigna S/ 1 200 al almacén de Luis Alberto Sánchez. La pérdida esperada de la Caja es S/ 6 300 sin protección y S/ 6 150 incluyendo gasto con protección. |
| Pulsa **Acercar mercado** y un punto verde | Cada punto representa un cliente ficticio. Verás su giro y saldo simulado. Los círculos naranja representan los tres mercados de referencia. |
| Baja la probabilidad local del almacén de 30 % a **25 %** | El almacén deja de cubrir su costo. El plan prefiere los estantes de Modelo de Virú. La ficha sigue mostrando la alternativa que estás comparando. |
| Pulsa **Restablecer**, luego sube el presupuesto a **S/ 1 520** | El comité combina el almacén y los estantes. Con cero presupuesto recomienda reservar. |
| Examina **Comparación → Ver la cuenta** y prueba una barrera | Verás por separado pérdida de la Caja, desembolso y mercadería conservada, además del umbral que cambia la decisión. |

![Vista del comité de prevención](docs/mesa.png)

## Qué hay detrás

Una regresión ajustada sobre cohortes sintéticas estima el cambio de probabilidad de impago según merma y días de cierre. Un optimizador compara combinaciones de medidas dentro del dinero y tiempo disponibles. El INEI identifica los mercados. CENEPRED documenta el peligro de inundación de Puente Virú. Las afiliaciones, puntos de negocios, saldos, probabilidades, costos y efectos de cada medida son supuestos. En campo se verificarían seguridad, cotizaciones, adopción y compras. El reducido margen bancario inicial hace especialmente importante cotizar el depósito.

- [Concepto en Word](docs/Concepto_Viru_RIE01.docx), [guía PDF](docs/Guia_Vigia_Viru.pdf) y [plantilla del piloto de 48 horas](docs/Viru_piloto_48h.xlsx).
- [Método y reproducción](demo_viru/protocolo.md), [fuentes del mapa](demo_viru/cartografia.md) y [ensayo histórico de la primera propuesta](prueba_viru/README.md).
- Para desarrollo local, desde la raíz ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre `http://127.0.0.1:8000/`. El simulador funciona con los recursos incluidos.

## Mensaje para el grupo

Equipo, vamos a probar qué haría Caja Trujillo antes de una inundación si solo tuviera S/ 1 200. En la demo pueden comparar tres mercados y ver cuándo un almacén, estantes o una barrera protegerían más mercadería y reducirían pérdidas de la Caja. Los negocios y los montos son simulados.

Si les falta, [acepten la invitación](https://github.com/Arturo-GA/vigia-viru/invitations). Luego [abran la demo](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1). Si aparece el editor, entren a **Puertos → 8000 → 🌐**. Prueben bajar de 30 % a 25 % la probabilidad en Luis Alberto Sánchez y miren adónde se mueve el presupuesto. [Aquí está la guía PDF](https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf).

Codespaces es una computadora en el navegador. Cada cuenta personal Free tiene 120 horas-núcleo y 15 GB-mes al mes. Esta prueba de diez minutos usa veinte minutos-núcleo en la máquina de dos núcleos y cabe en la cuota si tienen saldo. **Al terminar, [vayan a sus Codespaces](https://github.com/codespaces) → ⋯ → Stop codespace** para detener el cómputo.
