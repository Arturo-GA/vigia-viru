# Vigía | Prevención de pérdidas en mercados

**Propuesta del equipo para Caja Trujillo · Cajathón 2026 · RIE-01**

Si el agua arruina la mercadería comprada a crédito, un puesto puede quedarse sin dinero para reabrir y pagar su cuota. **Vigía ayuda a decidir qué medida preventiva recomendar, cuánto podría aportar la Caja y cuándo conviene reservar los fondos.**

En la primera prueba tienes S/ 1 200 y dos opciones en Chiclayo. El Mercado Modelo concentra más dinero prestado. En José Balta, un proveedor puede ayudar a pagar una barrera, pero instalarla toma un día entero. **El aviso de SENAMHI es real. Los préstamos, las ofertas y los resultados económicos son simulados.**

**Abrir la demo interactiva en privado**

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

![Pantalla de decisiones de Vigía. Se comparan los estantes en el Modelo con la barrera en José Balta bajo las mismas condiciones.](docs/chiclayo.png)

## La prueba de dos minutos

1. En **¿Dónde actuar en Chiclayo antes de la lluvia?**, empieza con **Sin aporte**. Priorizar el mayor saldo lleva a gastar S/ 900 en el Modelo para evitar S/ 825 de pérdida crediticia. Una revisión completa permite reservar el dinero.
2. Pulsa **Siguiente escenario**. En **Solo carta**, un proveedor ofrece S/ 1 100. Falta verificar el acceso donde se instalaría la barrera. Con **Carta y ficha técnica**, la Caja aportaría S/ 300 para evitar S/ 780 de pérdida. El beneficio esperado es S/ 480.
3. Elige **Quedan 23 horas**. La misma barrera ya no llegaría a tiempo. Después de elegir puedes abrir **Revelar lo que se reportó después** y leer qué ocurrió de verdad en el Modelo.

Excel completo llega a las mismas cuatro decisiones que Vigía. Los resultados de un piloto deberán decir si reunir y revisar los expedientes con la aplicación ahorra tiempo o previene errores en la práctica. La cartera de Chiclayo contiene 15 créditos ficticios por S/ 280 000. [Ver las cuentas y el aviso](docs/Prueba_Chiclayo.md)

## Entrar y salir de Codespaces

Codespaces es una computadora de GitHub que se usa desde el navegador. Cada integrante abre su propio entorno privado con la cuenta invitada.

| Si te aparece esto | Qué hacer |
|---|---|
| Todavía no puedes ver el repositorio | Acepta la invitación con la cuenta a la que se envió. https://github.com/Arturo-GA/vigia-viru/invitations |
| Primera visita a la rama **comite-preventivo** | En el enlace de la demo pulsa **Create new codespace**. |
| Ya creaste uno para **comite-preventivo** | Pulsa **Resume this codespace**. Una copia limpia se actualiza al arrancar. |
| Ves el README o el editor | Abre **Puertos / Ports**, busca **8000** y pulsa el globo para abrir la demo. La dirección del globo es personal. |
| Terminaste la prueba | En https://github.com/codespaces busca **vigia-viru**, pulsa **⋯ → Stop codespace**. Cerrar la pestaña puede dejar el cómputo activo. |

**Cuota.** GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes al mes. Diez minutos con dos núcleos consumen 20 minutos-núcleo. Es gratuito mientras tengas saldo disponible. Detener el entorno corta el cómputo. Los archivos ocupan almacenamiento mientras lo conserves. [Condiciones de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

<details>
<summary>Si no aparece el puerto 8000 o sigues viendo una versión anterior</summary>

En el editor usa **Ctrl + Shift + P** y busca **Ports: Focus on Ports View**. Si el puerto sigue sin aparecer, abre **Terminal → Nueva terminal** y ejecuta `bash .devcontainer/iniciar.sh`. Para actualizar una copia limpia ya encendida en **comite-preventivo**, ejecuta `git pull --ff-only` y recarga la aplicación. Si tienes cambios propios, consérvalos y crea otro entorno desde el enlace de la demo.

</details>

## Material para el equipo y para el jurado

| Material | Para qué sirve |
|---|---|
| [Guía ilustrada en PDF](docs/Guia_Vigia_Viru.pdf) | Empezar por Chiclayo, interpretar cada importe y recorrer el simulador general. |
| [Concepto para el formulario](docs/Concepto_24.md) · [Versión Word](docs/Concepto_Viru_RIE01.docx) | Leer los ocho componentes que solicitan las bases y qué desarrollaríamos durante las dos jornadas. |
| [Excel de Chiclayo](docs/Comparacion_Chiclayo.xlsx) | Cambiar saldos, aportes o plazos, inspeccionar las fórmulas y contrastar la recomendación. |
| [Preparar la final](docs/Preparar_la_final.md) | Revisar los cuatro criterios del jurado, las preguntas para el Owner y la evidencia pendiente. |
| [Campaña de tres mercados](docs/Escenarios_de_campana.md) · [Excel del piloto](docs/Viru_piloto_48h.xlsx) | Probar compras adicionales, aportes externos, cobertura y costo de una campaña más amplia. |
| [Método](demo_viru/protocolo.md) · [Fuentes del mapa](demo_viru/cartografia.md) | Auditar los datos, el modelo sintético, sus limitaciones y la procedencia de la cartografía. |

En **Abrir el simulador general** también puedes explorar el almacén de Virú y ver qué cambia si los comerciantes invierten más al tener protección. Ese ejercicio parte de 48 horas y permite varias medidas. Las compras futuras, los aportes y la rentabilidad posterior requieren evidencia de campo.

**Ejecución local.** Desde la raíz ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre `http://127.0.0.1:8000/`. Para reconstruir el cuaderno se usa `python demo_viru/cuaderno.py`. El navegador carga la fuente y las imágenes desde el proyecto. El diseño toma como referencia la paleta y la tipografía públicas de Caja Trujillo. [Estilos de referencia](https://www.cajatrujillo.com.pe/estilos/cssOutFit.css)

## Mensaje para compartir con el grupo

```text
Equipo, estamos preparando Vigía para el reto de riesgos climáticos de Caja Trujillo. Cuando se inunda un puesto, el comerciante puede perder lo que compró para vender y quedarse sin dinero para reabrir o pagar su cuota. Queremos ayudar a la Caja a decidir dónde todavía valdría la pena financiar o coordinar prevención.

En la demo deciden qué hacer con S/ 1 200 ante un aviso real de Chiclayo. Pueden elegir estantes para el Mercado Modelo o una barrera en José Balta. Prueben «Solo carta», luego «Carta y ficha técnica» y al final «Quedan 23 horas». Miren qué cambia si el proveedor aporta plata o si ya no queda tiempo. La cartera y los importes son simulados.

Si todavía no aceptaron la invitación al repositorio privado, entren con su cuenta aquí:
https://github.com/Arturo-GA/vigia-viru/invitations

Demo interactiva:
https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

GitHub les presta una computadora privada en el navegador, llamada Codespace. La primera vez pulsen «Create new codespace». «Resume this codespace» sirve si ya crearon uno en comite-preventivo. Si ven el editor, abran Puertos → 8000 → globo.

La cuenta personal gratuita incluye 120 horas-núcleo y 15 GB-mes al mes. Diez minutos de demo en dos núcleos consumen 20 minutos-núcleo y son gratis dentro de su saldo. Al terminar entren a https://github.com/codespaces y elijan vigia-viru → ⋯ → Stop codespace. Cerrar la pestaña puede dejarlo encendido.

Guía ilustrada y concepto:
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf
https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
```
