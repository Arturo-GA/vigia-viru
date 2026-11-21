# Vigía Virú

**¿Estás viendo este README dentro de Codespaces? [Abrir la mesa del asesor con V19](./Vigia_Viru.ipynb).** También puedes pulsar el icono **Explorador** (dos hojas, a la izquierda) y hacer doble clic en **Vigia_Viru.ipynb**. Los controles están guardados en el cuaderno. Basta con bajar a **Cola de atención**.

Mesa de atención para un asesor de microfinanzas durante una interrupción climática. Se puede seleccionar un negocio, revisar sus días de inventario y el cruce declarado del puente, registrar una atención y comparar cuántos casos urgentes se resuelven antes de su plazo. El corredor y el aviso son históricos. Los 30 negocios y sus desenlaces son simulados.

**[Desde GitHub, iniciar o retomar mi Codespace privado](https://codespaces.new/Arturo-GA/vigia-viru?quickstart=1)**

[Guía para usar la demo con V19](docs/V19.md) · [PDF del proyecto, el piloto, los costos y el alcance](docs/Guia_Vigia_Viru.pdf)

## Entrar por primera vez

1. Inicia sesión con la cuenta invitada y [acepta tu invitación al repositorio](https://github.com/Arturo-GA/vigia-viru/invitations).
2. Abre el enlace para iniciar o retomar tu Codespace. GitHub te ofrece crear tu entorno privado la primera vez (**Create a new codespace**) o retomar el que ya tienes (**Resume this codespace**). Cada integrante usa su propia cuenta y su cuota. El enlace abre en el navegador.
3. Abre **Vigia_Viru.ipynb** si el editor no lo muestra ya. Baja a la mesa interactiva. **V19** aparece seleccionado. Usa **Priorizar por → Alerta distrital** para cambiar la lista. Los controles funcionan directamente en el cuaderno y el turno dura hasta que vuelvas a abrirlo.
4. **Al terminar,** abre [tus Codespaces](https://github.com/codespaces) y pulsa **… → Stop codespace** junto a tu sesión. Cerrar la pestaña deja el entorno encendido hasta que expire por inactividad. [Cómo detener un Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace)

GitHub Free personal incluye 120 horas-núcleo y 15 GB-mes de almacenamiento al mes. Una prueba de 10 minutos con dos núcleos consume 20 minutos-núcleo. Al detener el entorno cesa el cómputo y el almacenamiento sigue contando. [Cuotas y condiciones de GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)

También puedes abrir [el cuaderno en el editor web gratuito de GitHub](https://github.dev/Arturo-GA/vigia-viru/blob/main/Vigia_Viru.ipynb) con una cuenta que tenga acceso al repositorio y al editor. La primera vez, el editor puede pedirte que inicies sesión con GitHub. [Cómo funciona github.dev](https://docs.github.com/en/codespaces/the-githubdev-web-based-editor)

![Mesa de atención de Vigía Virú, con la cola de negocios y la explicación que ve el asesor](docs/mesa.png)

## Probar el turno

1. En **Mesa de atención**, deja **Modelo de IA** y **Todos**. Abre **V19 · Verduras**. Mira su día de reserva, la declaración de cruce y el plazo de 30 minutos. Pulsa **Registrar atención** y **Confirmar atención**. Si es tu primera gestión, quedan 54 minutos.
2. En **Ensayo comparativo**, selecciona **60 min**. En **Auditar el orden de atención**, alterna entre **Modelo de IA** y **Alerta distrital**. La IA atiende a V19 en el minuto 24. La alerta deja a ese negocio fuera de las primeras diez gestiones.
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
- [Qué cambia con el Comunicado n.º 5 y cuánto aporta saber la ruta](demo_viru/protocolo.md#qué-cambia-con-el-comunicado-nº-5)
- [Análisis original de rutas y abastecimiento](prueba_viru/README.md)
- [Los 30 negocios simulados](prueba_viru/resultados/negocios_30.csv)
- [Fuentes, enlaces de origen y huellas SHA-256](prueba_viru/datos/fuentes.csv)
- [Concepto del desafío y presupuesto del piloto](docs/)
