# VitaComun4Claude

**Base común de conocimiento para portar juegos a PS Vita con ayuda de Claude** (Valdis Story, Momodora, Aquatic Adventure, Rivals of Aether, NEO Scavenger, Sea Salt, 12 is Better Than 6, FTLVita…).
**Shared knowledge base for porting games to the PS Vita with Claude's help.**

Qué hay / What is here: hardware medido, entorno y herramientas, decompilación y datos, runners y AOT, rendimiento, pruebas, vita-agent, publicación, errores y soluciones, mejoras y cheats, menú MODS (fuentes), recortes aceptados, patrón táctil, LiveArea/logos (formato), plantillas de README, scripts y fuentes OFL.

> Solo documentación y herramientas **genéricas**: ni datos, ni código decompilado, ni arte de ningún juego. Los datos de consolas y direcciones de red son locales y no se publican.
> Documentation and **generic** tools only: no game data, decompiled code or game art. Console/network details are kept local.


Prompt para usarlo:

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
- Al terminar algo útil para otros ports, añádelo a _VitaComun sin cambiar lo que escribieron otros.

**Cómo usarlo con Claude / How to use it with Claude:** *"Lee `conocimiento/00_INDICE.md` y las guías que apliquen antes de empezar."* / *"Read `conocimiento/00_INDICE.md` and the guides that apply before starting."*

## Documentos / Documents

### Raíz / Root

| Archivo | Contenido |
|---|---|
| [HERRAMIENTAS.md](HERRAMIENTAS.md) | Todas las herramientas de todos los proyectos (ES/EN) · All tools used across projects |
| [ENTORNO.md](ENTORNO.md) | PC + Vita: instalación y problemas conocidos |
| [HARDWARE_VITA.md](HARDWARE_VITA.md) | Límites y mediciones reales de la consola |

### conocimiento/

| Archivo | Contenido |
|---|---|
| [conocimiento/00_INDICE.md](conocimiento/00_INDICE.md) | Conocimiento de ports a PS Vita — índice |
| [conocimiento/01_ARRANQUE_DE_PROYECTO.md](conocimiento/01_ARRANQUE_DE_PROYECTO.md) | 01 · Arranque de un proyecto nuevo |
| [conocimiento/02_SETUP_PC_Y_COMPILAR.md](conocimiento/02_SETUP_PC_Y_COMPILAR.md) | 02 · Preparar el PC y compilar |
| [conocimiento/03_DECOMPILACION_Y_DATOS.md](conocimiento/03_DECOMPILACION_Y_DATOS.md) | 03 · Decompilación, análisis y datos del juego |
| [conocimiento/04_RUNNER_Y_AOT.md](conocimiento/04_RUNNER_Y_AOT.md) | 04 · Runner propio y AOT |
| [conocimiento/05_HARDWARE_Y_RENDIMIENTO.md](conocimiento/05_HARDWARE_Y_RENDIMIENTO.md) | 05 · Hardware de la Vita y rendimiento |
| [conocimiento/06_PRUEBAS_Y_VERIFICACION.md](conocimiento/06_PRUEBAS_Y_VERIFICACION.md) | 06 · Pruebas y verificación |
| [conocimiento/07_VITA_AGENT_RAPIDO.md](conocimiento/07_VITA_AGENT_RAPIDO.md) | 07 · vita-agent: conectar y trabajar rápido |
| [conocimiento/08_EXPORTAR_Y_PUBLICAR.md](conocimiento/08_EXPORTAR_Y_PUBLICAR.md) | 08 · Exportar, publicar y respaldar |
| [conocimiento/09_ERRORES_Y_SOLUCIONES.md](conocimiento/09_ERRORES_Y_SOLUCIONES.md) | 09 · Errores vistos y su solución |
| [conocimiento/10_MEJORAS_Y_MODOS.md](conocimiento/10_MEJORAS_Y_MODOS.md) | 10 · Mejoras, mods y modos nuevos |
| [conocimiento/11_HISTORIA_VALDIS.md](conocimiento/11_HISTORIA_VALDIS.md) | 11 · Cronología de Valdis Story PSVITA |
| [conocimiento/12_LECCIONES_MOMODORA.md](conocimiento/12_LECCIONES_MOMODORA.md) | 12 · Lecciones de Momodora (GameMaker 1.4 compilado con YYC) |
| [conocimiento/13_COMPARATIVA_DE_PROYECTOS.md](conocimiento/13_COMPARATIVA_DE_PROYECTOS.md) | 13 · Comparativa de proyectos: motores, mejoras y recortes |
| [conocimiento/14_FUENTES_EN_MODS.md](conocimiento/14_FUENTES_EN_MODS.md) | 14 · Fuentes en el menú MODS (obligatorio en los siguientes ports) |
| [conocimiento/15_LECCIONES_VALDIS_1.0.md](conocimiento/15_LECCIONES_VALDIS_1.0.md) | 15 · Lecciones de Valdis, de la 0.9.4 a la 1.0.1 (30-11 a 8-12-2026) |
| [conocimiento/16_CONVERTIDOR_EN_PC.md](conocimiento/16_CONVERTIDOR_EN_PC.md) | 16 · Convertidor en PC: publicar sin repartir nada del juego |
| [conocimiento/17_LECCIONES_FTLVITA.md](conocimiento/17_LECCIONES_FTLVITA.md) | 17 · Lecciones de FTLVita (FTL: Faster Than Light en Vita, ruta C++ limpia) |
| [conocimiento/18_LECCIONES_SHOTGUNK_1.0.md](conocimiento/18_LECCIONES_SHOTGUNK_1.0.md) | 18 · Lecciones de ShotgunK Vita 1.0 (runtime C + Lua/LuaJIT, juego con mods) |
| [conocimiento/19_LECCIONES_TRANSISTORVITA.md](conocimiento/19_LECCIONES_TRANSISTORVITA.md) | Lecciones de TransistorVita (Transistor, XNA/C# → C++ con vitaGL y Lua 5.1) |
| [conocimiento/20_REGLAS_BASICAS.md](conocimiento/20_REGLAS_BASICAS.md) | 20 · Reglas básicas de todos los ports |

### guias/

| Archivo | Contenido |
|---|---|
| [guias/ESTRUCTURA_REPOS.md](guias/ESTRUCTURA_REPOS.md) | Guía base para publicar un port de PS Vita |
| [guias/INSTALAR_PC_NUEVO_VALDIS.md](guias/INSTALAR_PC_NUEVO_VALDIS.md) | Montar el entorno completo en un PC nuevo (solo con Claude instalado) |
| [guias/LECCIONES_PORT_FLASH_NEOSCAVENGER.md](guias/LECCIONES_PORT_FLASH_NEOSCAVENGER.md) | Lecciones del port de NEO Scavenger (Flash/AS3 → C++ → PS Vita) |
| [guias/LIVEAREA.md](guias/LIVEAREA.md) | Icono y LiveArea de un port a PS Vita (guía base) |
| [guias/PATRON_CONTROLES_RATON_A_VITA.md](guias/PATRON_CONTROLES_RATON_A_VITA.md) | NEO Scavenger PS Vita — Controles (táctil, panel trasero y mando) |
| [guias/PROMPT_PROYECTO_NUEVO.md](guias/PROMPT_PROYECTO_NUEVO.md) | Prompt para empezar un port nuevo |
| [guias/PUBLICAR_EJEMPLO_VALDIS.md](guias/PUBLICAR_EJEMPLO_VALDIS.md) | Publicar en GitHub (GitHub Desktop) y crear el Release |
| [guias/TOUCH_MENUS_Y_COMBATE.md](guias/TOUCH_MENUS_Y_COMBATE.md) | Táctil frontal en un port de juego de mandos (patrón de FTLVita) |
| [guias/TURNOS_DE_VITAS.md](guias/TURNOS_DE_VITAS.md) | Turnos rotativos de Vitas entre ports |
| [guias/VITA_AGENT.md](guias/VITA_AGENT.md) | vita-agent: instalación y uso (controlar la Vita desde el PC) |

### herramientas/ y recursos/

| Ruta | Contenido |
|---|---|
| `herramientas/vita/` | `deploy_port.sh`, `vita_pasos.sh`, `vita_reserva.sh`, `setup_wsl_agent.sh`, `bootstrap_noninteractive.py`, `mkpak2.py`, `modmgr.h`, `make_controls_ftlvita.py` (plantilla del mapa de controles) |
| `herramientas/flash/` | Traductor AS3 → C++17 (`as3cpp`), runtime, extractor de fuentes |
| `herramientas/convertidor/` | Convertidor de doble clic de ejemplo (`CONVERTIR.bat`) |
| `herramientas/sincronizar_repo.py` | Este mismo repositorio se genera con él desde la carpeta local |
| `recursos/fuentes/` | 15 fuentes con licencia SIL OFL 1.1 para el menú MODS, con sus licencias |

## Licencias / Licenses
Las fuentes de `recursos/fuentes/` conservan su licencia OFL (ver `LICENCIAS.md`). El resto es documentación y scripts de uso libre; los programas de terceros (VitaSDK, vitaGL, JPEXS, UTMT, stb…) tienen sus propias licencias.
