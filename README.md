# VitaComun4Claude

**Base común de conocimiento para portar juegos a PS Vita con ayuda de Claude** (Valdis Story, Momodora, Aquatic Adventure, Rivals of Aether, NEO Scavenger, Sea Salt, 12 is Better Than 6, FTLVita…).
**Shared knowledge base for porting games to the PS Vita with Claude's help.**

Qué hay / What is here: hardware medido, entorno y herramientas, decompilación y datos, runners y AOT, rendimiento, pruebas, vita-agent, publicación, errores y soluciones, mejoras y cheats, menú MODS (fuentes), recortes aceptados, patrón táctil, LiveArea/logos (formato), plantillas de README, scripts y fuentes OFL.

> Solo documentación y herramientas **genéricas**: ni datos, ni código decompilado, ni arte de ningún juego. Los datos de consolas y direcciones de red son locales y no se publican.
> Documentation and **generic** tools only: no game data, decompiled code or game art. Console/network details are kept local.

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
| [conocimiento/21_LECCIONES_STAROFPROVIDENCE.md](conocimiento/21_LECCIONES_STAROFPROVIDENCE.md) | 21 · Lecciones de Star of Providence (GameMaker, runner propio) |
| [conocimiento/22_LECCIONES_DEADESTATE.md](conocimiento/22_LECCIONES_DEADESTATE.md) | 22 · Lecciones de Dead Estate (GameMaker bytecode 17, runner propio) |
| [conocimiento/23_RECORTES_Y_ATAJOS.md](conocimiento/23_RECORTES_Y_ATAJOS.md) | 23 · Recortes y atajos: regla para llegar a los fps |
| [conocimiento/24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md](conocimiento/24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md) | 24 · Qué convierte la Vita y qué se hace en el PC |
| [conocimiento/25_ZIP_PARA_OTRA_VITA.md](conocimiento/25_ZIP_PARA_OTRA_VITA.md) | 25 · En cada release, un zip para jugar en otra Vita |
| [conocimiento/26_PANTALLA_DE_CARGA_E_INICIAL.md](conocimiento/26_PANTALLA_DE_CARGA_E_INICIAL.md) | 26 · Pantalla de carga y pantalla inicial (estándar) |
| [conocimiento/27_JUGAR_EN_RED_LOCAL.md](conocimiento/27_JUGAR_EN_RED_LOCAL.md) | 27 · Jugar en red local de 2 a 4 (una consola por jugador) |
| [conocimiento/28_CHECKPOINT.md](conocimiento/28_CHECKPOINT.md) | 28 · Checkpoint: que otra sesión pueda seguir donde te quedaste |
| [conocimiento/29_DOS_VPK_JUGAR_Y_PRUEBAS.md](conocimiento/29_DOS_VPK_JUGAR_Y_PRUEBAS.md) | 29 · Dos VPK: uno para jugar y otro para pruebas |
| [conocimiento/32_REVIVIR_EL_ONLINE_DE_STEAM.md](conocimiento/32_REVIVIR_EL_ONLINE_DE_STEAM.md) | 32 · Revivir el modo en línea original de un juego de Steam, por Wi-Fi |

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
| `herramientas/release/zip_otra_vita.py` | Zip personal con todo para jugar en otra Vita (regla en `conocimiento/25`) |
| `herramientas/convertidor/` | Convertidor de doble clic de ejemplo (`CONVERTIR.bat`) |
| `herramientas/sincronizar_repo.py` | Este mismo repositorio se genera con él desde la carpeta local |
| `recursos/fuentes/` | 15 fuentes con licencia SIL OFL 1.1 para el menú MODS, con sus licencias |

## Licencias / Licenses
Las fuentes de `recursos/fuentes/` conservan su licencia OFL (ver `LICENCIAS.md`). El resto es documentación y scripts de uso libre; los programas de terceros (VitaSDK, vitaGL, JPEXS, UTMT, stb…) tienen sus propias licencias.

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/20_PSVITAALIVE_CATALOGO.md](conocimiento/20_PSVITAALIVE_CATALOGO.md) | 20 · PSVitaAlive: la ficha JSON de un port (catálogo de apps) |
| [conocimiento/24_LECCIONES_VAGANTE.md](conocimiento/24_LECCIONES_VAGANTE.md) | 24 · Lecciones de Vagante (motor propio en C++ sobre los datos del juego) |
| [conocimiento/30_QUE_LLEVA_CADA_RELEASE.md](conocimiento/30_QUE_LLEVA_CADA_RELEASE.md) | 30 · Qué lleva cada release en GitHub |
| [conocimiento/31_LECCIONES_RINGO_ISHIKAWA.md](conocimiento/31_LECCIONES_RINGO_ISHIKAWA.md) | 31 · Lecciones de The friends of Ringo Ishikawa (GameMaker 2.3+, bytecode 17, runner propio) |
| [guias/LOGROS_LOCALES.md](guias/LOGROS_LOCALES.md) | Logros locales en los ports de PS Vita |
| [guias/RENDIMIENTO_60FPS.md](guias/RENDIMIENTO_60FPS.md) | Rendimiento: recortes permitidos para llegar a 60 fps |
| [guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md](guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md) | Teletransporte y recorrido de salas (todas las salas, una por una) |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/33_TRADUCTOR_DIRECTO_X86_A_VITA.md](conocimiento/33_TRADUCTOR_DIRECTO_X86_A_VITA.md) | 33 · Traductor directo de x86 a la Vita, y cómo comprobar que calcula lo mismo |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/34_LECCIONES_ARREST_OF_A_STONE_BUDDHA.md](conocimiento/34_LECCIONES_ARREST_OF_A_STONE_BUDDHA.md) | 34 · Lecciones de Arrest of a stone Buddha (GameMaker Studio 1.4, bytecode 16, motor de Ringo adaptado) |
| [conocimiento/38_PANTALLA_FIJA_CONTROLES_Y_BOTONES.md](conocimiento/38_PANTALLA_FIJA_CONTROLES_Y_BOTONES.md) | 38 · Pantalla fija, controles de la Vita y botones con su nombre correcto |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/35_HERRAMIENTA_DEL_VPK_PERSONAL.md](conocimiento/35_HERRAMIENTA_DEL_VPK_PERSONAL.md) | 35 · Cada port sube su herramienta para hacer el VPK personal |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/36_RELEASE_VPK_PUBLICO_HERRAMIENTA_Y_README.md](conocimiento/36_RELEASE_VPK_PUBLICO_HERRAMIENTA_Y_README.md) | 36 · Cada release: VPK público, herramienta del VPK personal y README al día |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/37_LECCIONES_CROSSCODE.md](conocimiento/37_LECCIONES_CROSSCODE.md) | 37 — Lecciones de CrossCode (JavaScript traducido a C++, medido el 28-12-2026) |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/39_LECCIONES_DRAINUS.md](conocimiento/39_LECCIONES_DRAINUS.md) | 39 · Lecciones de DRAINUS (GameMaker 2.3 o posterior, YYC de 64 bits, matamarcianos) |

### Nuevos / New

| Archivo | Contenido |
|---|---|
| [conocimiento/40_HERRAMIENTA_VPK_PERSONAL_Y_COMPILADOR_WEB.md](conocimiento/40_HERRAMIENTA_VPK_PERSONAL_Y_COMPILADOR_WEB.md) | 40 · Herramienta del VPK personal: lo aprendido y un compilador que corre en el navegador (Joylancer) |
