# Vigía | ¿Qué grupo puede proteger su próximo pedido?

**RIE-01 · Microfinanzas resilientes al clima · Cajathón 2026**

Una carretera se interrumpe. Dos mercados en distritos distintos reciben pedidos en camiones distintos que pasan por el mismo tramo. El equipo de Riesgos de Caja Trujillo tiene tiempo para verificar un grupo antes de que los proveedores despachen. En esta demo tú eliges a quién dedicar ese tiempo y compruebas qué ocurre cuando uno de los camiones ya salió.

**Abrir la demo privada en el navegador**

https://codespaces.new/Arturo-GA/vigia-viru/tree/comite-preventivo?quickstart=1

## Probarla en dos minutos

1. Abre el expediente inicial. Lee las fichas de los grupos y el parte disponible. Revisa la ruta confirmada, hasta qué hora es modificable el pedido y si el proveedor ya avisó. Una relación histórica sirve para investigar su vigencia.
2. **Elige antes de revelar a Vigía** para ensayar como analista. Primero puedes marcar todos los grupos con una dependencia vigente de T-01. Luego elige el único grupo que verificarías. La demo contrasta por separado qué vínculo detectaste y qué decisión tomaste. Solo la primera lectura de esta cartera en la sesión sirve como intento sin revelar. También puedes ir directo a la decisión.
3. Cambia el escenario a **camión que ya salió**. Compara a quién asigna la Caja su única verificación. El grupo original puede seguir expuesto aunque haya vencido esa oportunidad comercial. Prueba después la falta de stock o el aviso que el proveedor ya entregó por su cuenta.
4. En el lector de partes, prueba un texto de cierre y después una actualización de reapertura. Revisa qué interpreta, qué deja pendiente y cómo cambia la decisión cuando aplicas el parte.

Las dependencias documentadas en fuentes públicas se distinguen de las fichas del ejercicio. Los grupos, pedidos, confirmaciones, plazos y desenlaces comerciales son ficticios. La referencia de un analista con reglas completas puede empatar con Vigía. Una elección distinta de la tuya identifica una diferencia en esa partida. La superioridad sobre profesionales y el ahorro real requieren pruebas independientes.

## Entrar y detener Codespaces

Cada integrante inicia sesión con la cuenta invitada y abre su propia computadora privada en el navegador. La primera vez, acepta la invitación y pulsa **Create new codespace** en el enlace de la demo. Si ya creaste uno en la rama **comite-preventivo**, pulsa **Resume this codespace**. Si ves el editor, abre **Puertos / Ports → 8000 → icono del globo**. Ese enlace es personal.

Invitación al repositorio: https://github.com/Arturo-GA/vigia-viru/invitations

GitHub Free personal incluye **120 horas-núcleo y 15 GB-mes de almacenamiento por mes**. Una prueba de diez minutos en una máquina de dos núcleos consume veinte minutos-núcleo y entra en la cuota si tienes saldo disponible. **Al terminar**, entra a https://github.com/codespaces y pulsa **⋯ → Stop codespace** junto a *vigia-viru*. Cerrar la pestaña puede dejar el cómputo activo. Detener el entorno corta el cómputo y conservas los archivos, que siguen ocupando almacenamiento. [Condiciones de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

<details>
<summary>Si aparece una pantalla de la versión anterior</summary>

En un Codespace limpio y ya abierto en **comite-preventivo**, ejecuta `git pull --ff-only` y `bash .devcontainer/iniciar.sh` en la terminal. Abre de nuevo el globo del puerto **8000** y recarga la pestaña. Si conservas trabajo propio, usa **Create a new one** desde el enlace de la demo. El cuaderno **Prevencion_Mercados.ipynb** contiene la versión del prototipo guardada en tu copia.

</details>

## Material del equipo

- **Defensa en PDF.** Guion del pitch, objeciones del jurado, evidencia histórica y alcance de la primera demo. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Defensa_Vigia.pdf
- **Concepto actualizado.** Alcance actual y trabajo que se propone para la presencial. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Concepto_24.md
- **Prueba con jurado.** Cómo ensayar con un analista, medir oportunidades y decidir si continuar. https://github.com/Arturo-GA/vigia-viru/blob/main/docs/Preparar_la_final.md

### Antecedentes financieros

El [ensayo histórico de Chiclayo](docs/Prueba_Chiclayo.md) compara cómo evaluar barreras y estantes con un Excel completo. La [guía del simulador anterior](docs/Guia_Vigia_Viru.pdf) y la [campaña de tres mercados](docs/Escenarios_de_campana.md) documentan ese trabajo. En el puerto privado siguen disponibles las rutas `/prueba-chiclayo.html` y `/general.html` para reproducirlo.

### Desarrollo local

Desde la raíz, ejecuta `python -m http.server 8000 --bind 127.0.0.1 --directory demo_viru/dist` y abre `http://127.0.0.1:8000/`. Para actualizar el cuaderno con los mismos archivos de la demo, usa `python demo_viru/cuaderno.py`.
