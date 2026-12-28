# Prompt para empezar un port nuevo

Copiar en una sesión nueva y rellenar lo que va entre `< >`. Las reglas completas están en [../conocimiento/20_REGLAS_BASICAS.md](../conocimiento/20_REGLAS_BASICAS.md); el prompt las manda leer en vez de repetirlas.

```text
Vamos a empezar un port nuevo a PS Vita.

- Juego: <NOMBRE> (<tienda y App ID>). Es mi copia legal.
- Carpeta del juego: <RUTA>
- Carpeta del proyecto: D:\Proyectos\<Nombre>Vita
- Objetivo: <30 o 60> FPS fijos
- Relojes: 500/222 MHz (los subo yo), salvo que ponga otra cosa aquí: <—>
- Vita de prueba: <número, o «la que esté libre»>
- Lo más importante para mí: <qué quiero ver primero>

Háblame en español y sin tecnicismos. Yo digo lo que quiero y lo que veo en pantalla; tú haces la ingeniería y manejas las herramientas.

Antes de escribir código:
1. Lee D:\Proyectos\_VitaComun\conocimiento\20_REGLAS_BASICAS.md entero: son las reglas de este proyecto. Después, 00_INDICE.md, 01_ARRANQUE_DE_PROYECTO.md, 09_ERRORES_Y_SOLUCIONES.md y las guías que apliquen a este motor. Si esa carpeta no existe, usa la copia de https://github.com/Botarguirix/VitaComun4Claude.
2. Comprueba que la copia es legal y anota versión, build y SHA-256. Si parece pirata, para y dímelo.
3. Consulta la documentación actual de Vita (VitaSDK, vitaGL, vkvita, psp2-tooling, wiki) y resúmeme lo que importa para este juego.
4. Mira qué herramientas ya están instaladas. Pídeme permiso antes de descargar otras (nombre, origen y tamaño).
5. Dame un informe de viabilidad con números: motor, API gráfica, CPU, GPU, RAM, VRAM y audio; ruta de dibujo elegida y por qué; qué irá justo; y qué se podrá publicar. Empieza por la versión más ambiciosa que pueda funcionar.
6. Crea CLAUDE.md (con las reglas propias del proyecto y un enlace a las básicas) y docs/ROADMAP.md con ✅ visto en la Vita, 🖥️ solo en PC y ⬜ pendiente.

Para ahí y espera mi visto bueno sobre la ruta.

Siempre:
- Pico por debajo de 381 MiB de RAM y 112 MiB de VRAM, y audio por debajo de 1 ms por frame. Dímelo en cada build, con la carga de cada núcleo.
- Nada es «funciona» hasta verlo en la Vita. Tras cada build: instalar, capturar y contarme en una o dos frases qué se ve y si cumple.
- Ante un fallo: primero el diagnóstico, luego el arreglo, luego volver a probar.
- Nada del juego ni código derivado de él en el repositorio ni en un VPK público.
- Reserva la Vita antes de usarla y suéltala al terminar (guias\TURNOS_DE_VITAS.md). No toques otros proyectos.
- Pregúntame antes de cada commit, push o release.
- Resolución fija y sin opciones de pantalla; controles y avisos con los botones de la Vita (cuadro, no X); táctil delantero, trasero y giro si ayudan al juego (conocimiento\38).
- En cada release, genera también el zip con todo lo necesario para jugar en otra Vita (conocimiento\25). Es para mí: no lo subas.
- Al terminar algo útil para otros ports, añádelo a _VitaComun sin cambiar lo que escribieron otros.
```
