# Vigía | Prevención compartida para mercados

En el Mercado Modelo de Chiclayo, ocho puestos de verduras quieren trasladar sus jabas a un almacén seco antes de la lluvia. En la mesa del comité puedes variar el aporte de la asociación, el cupo y la salida del camión. El aviso es histórico. Los puestos, los aportes y la oferta son simulados.

**Abrir la demo interactiva privada**

https://codespaces.new/Arturo-GA/vigia-viru/tree/reserva-chiclayo?quickstart=1

Entra con la cuenta invitada. Si aún falta aceptar la invitación: https://github.com/Arturo-GA/vigia-viru/invitations. La primera vez elige **Create a new codespace**. **Resume this codespace** sirve si ya creaste uno en la rama `reserva-chiclayo`. Si ves el editor, abre **Puertos / Ports → 8000 → globo**. Cada integrante usa su propio entorno. La pantalla correcta dice **¿Sale el traslado a tiempo?**

**Haz esta prueba.** Empieza en «Faltan S/20». Selecciona «S/20 confirmados» y verás 24 jabas de ocho puestos listas para evaluación. Reduce el cupo a 12 y faltarán S/80. Si el camión ya salió, quedan cero jabas con plan viable. En «Aviso y evidencia» encontrarás las fuentes y el límite de la IA de esta versión.

![Mesa del comité en la primera pantalla](docs/Reserva_Chiclayo.png)

**Al terminar**, entra en https://github.com/codespaces y pulsa **⋯ → Stop codespace**. GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes al mes. Con dos núcleos, 10 minutos consumen 20 minutos-núcleo. Detener el entorno corta el cómputo. El almacenamiento cuenta mientras lo conserves. La prueba entra en la cuota gratuita si tienes saldo. [Condiciones de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

## Material de esta versión

- Guía ilustrada con recorrido, definiciones y resultados. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Guia_Vigia_Viru.pdf
- Proyecto en PDF, con problema, decisión, impacto y alcance presencial. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Defensa_Vigia.pdf
- Concepto del 24. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
- [Concepto editable en Word](docs/Concepto_Viru_RIE01.docx) · [Plantilla en Excel para el mismo caso](docs/Reserva_Chiclayo.xlsx) · [Mensaje para WhatsApp](docs/Mensaje_equipo.md)
- [Aviso histórico del mercado](docs/fuentes/Aviso_103_Chiclayo.md) · [Prueba con tres campañas peruanas](evidencia/multicampana/README.md)

La mesa muestra los cambios de un caso precargado. El lector de documentos nuevos con IA, el registro de confirmaciones individuales y la comparación a ciegas se construirían o validarían en la presencial.

## Ejecutar en una copia local

Desde la raíz, ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre http://127.0.0.1:8000/reserva.html.
