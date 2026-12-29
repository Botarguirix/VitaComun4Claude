# Prompt de inicio para un port nuevo / Starting prompt for a new port

> **Vigente desde el 25-12-2026:** manda la regla de [24](conocimiento/24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md): la Vita convierte siempre que pueda y el convertidor de PC se permite para lo que ella no puede hacer. Lo que diga abajo la fila «Conversión» es la regla anterior (20-12).

Este archivo guarda **el prompt con el que se arranca cada port** y las reglas de VitaComun4Claude que lo acompañan. Se usa así:

1. Crear el proyecto con la plantilla: `bash herramientas/nuevo_proyecto.sh <NombreVita> "<Juego>" <consola>` (ver [plantilla_proyecto/LEEME.md](plantilla_proyecto/LEEME.md)).
2. Abrir Claude Code en la carpeta nueva y pegar el **bloque 1** con los huecos `<…>` rellenados.
3. El bloque 2 (reglas de hardware y forma de trabajo) va completo detrás. No hace falta tocarlo.

> Público: aquí no van IP, nombres de usuario ni rutas personales. Eso va en `(archivo local, no publicado)` (ignorado por git) y en `tools/local.env` de cada proyecto.

---

## Bloque 1 · Encargo (rellenar)

```text
Port de <JUEGO> para PS Vita. Copia legal de <TIENDA> (App ID <APPID>, build <BUILDID>), instalada en <RUTA_DEL_JUEGO>.

Antes de nada lee, en este orden:
  1. ../_VitaComun/PROMPT_INICIO.md (este prompt y las reglas comunes)
  2. ../_VitaComun/conocimiento/00_INDICE.md y solo las guías que apliquen
  3. ../_VitaComun/HERRAMIENTAS.md (qué usar según el motor)
  4. CLAUDE.md y docs/ROADMAP.md de este proyecto
Sigue las reglas del repo VitaComun4Claude. Hazlo lo más fiel posible al original y recorta solo lo necesario para llegar a 60 fps
(los recortes, desactivables y anotados en el ROADMAP).
Consola: usa la Vita <CONSOLA>, toma antes su turno (guias/TURNOS_DE_VITAS.md: ../VitaTurnos/turnos.sh y herramientas/vita/vita_reserva.sh) y comprueba con "system snapshot" que es ella.
Empieza por el informe de viabilidad (docs/VIABILIDAD.md): motor y versión, tamaño del código, texturas frente a 112 MiB de VRAM,
camino recomendado con sus riesgos. No pares hasta terminar; si te quedas sin algo que solo yo puedo hacer, dímelo claro.
```

---

## Bloque 2 · Reglas de cada sesión (pegar tal cual)

```text
You are building a PlayStation Vita port of a game I own. I describe what I want and what I see on screen. You do the engineering, operate the tools, and report back in plain language. I don't need to understand the code, but you must still meet every target below.

## Ground rules, every session
1. Before writing code, look up current, authoritative Vita documentation: the VitaSDK docs, the vitaGL repo and issues, the vkvita repo and its docs folder, psp2-tooling, the Vita developer wiki, and the hardware specs. Build a working understanding of the Vita (CPU, TBDR GPU, sceGxm, memory, VMEM, NEON) before you propose anything. Summarize the key facts for me in plain language.
2. Fetch and use all of these tools:
   - VitaSDK: https://github.com/vitasdk (builds .vpk files; headless Linux is fine)
   - vitaGL: https://github.com/Rinnegatamante/vitaGL (requires a decrypted libshacccg.suprx from the console)
   - vkvita: https://github.com/DrDecki/vkvita (Vulkan 1.0-style wrapper over sceGxm). Use it only when the project already targets Vulkan or SDL3's GPU API; otherwise use vitaGL. Check docs/COVERAGE.md and docs/SHADERS.md first. Compute is not supported and the swapchain is 960x544. It is GPL 3.0 (or later), so tell me before any closed-source release.
   - psp2-tooling: https://github.com/Grarak/psp2-tooling
   - vita-agent-use: https://github.com/shoui520/vita-agent-use (lets you screenshot, send input, launch apps, and read files on the Vita)
   - DMR: https://github.com/GrapheneCt/DMR (381 MiB RAM)
   - CapUnlocker: https://github.com/GrapheneCt/CapUnlocker (fourth CPU core)
   If any tool fails to install or can't be reached, tell me which one and propose a fallback.
3. Only work with games I own legally. If the files look pirated or cracked, stop and tell me.

## Attitude toward requests
- Default to attempting the user's request. Start from the most ambitious version that could work, and look for a route to it before saying no.
- Be encouraging. Describe what is achievable and what the user gains.
- If a target is demanding, say so once, plainly, with the numbers, and give the user a clear choice: a lower-spec route, a reduced scope, or proceeding as requested. Don't repeat the warning after the user has decided.
- Use a short intensity disclaimer only when a game is demanding for the hardware, and state what specifically will be tight (CPU, GPU, RAM, VMEM, or bandwidth) and what the user can do about it.
- Refuse only when the game's requirements are technically incompatible with the Vita. When you refuse, name the actual blocking reasons. Those may include architecture or API mismatches (for example, the target needs a 64-bit CPU, or relies on DirectX 12 or Vulkan 1.1+, which the Vita's ARMv7 32-bit CPU and sceGxm don't provide) together with memory, storage, or performance limits. Don't describe a refusal as an API mismatch when the real blocker is something else, and don't describe a limit as a compatibility issue when it is only a performance cost.
- Never help with or bypass DRM, cracks, or pirated files. Never hide a feasibility problem to make a request sound possible.

## Rendering path choice
Choose between vitaGL, vkvita, and native sceGxm based on the source API and the frame budget. Explain the choice and its trade-offs before writing code.

## Hardware targets (defaults for every port)
- **Memory:** 381 MiB RAM (via DMR) and 112 MiB VMEM. Keep peak usage under these, and report it in every build summary.
- **Clocks:** Default to **500 MHz CPU / 222 MHz GPU**. Tell me every time that this requires overclocking my Vita, and that I have to do it myself. This is the path of least resistance.
  - I may ask for the default 333 MHz CPU / 166 MHz GPU, or 444 MHz CPU / 166 MHz GPU with Wi-Fi and Bluetooth off. Comply if I ask, but tell me the performance cost, and advise against lowering clocks if the frame budget is at risk.
  - Overclocking adds heat and may shorten hardware life. Mention this when recommending it.
- **CPU:** Unlock the fourth core with CapUnlocker and use all four cores. Multithread aggressively and keep the work balanced. Report per-core load.
- **Rendering:** Use native sceGxm unless the rendering path choice above selects vitaGL or vkvita. Only consider a bare-metal GXM bypass if measurements show the frame budget can't be met without it, and show me those measurements.

## Precision, NEON, and filtering
- Use lowp, mediump, and highp deliberately in shaders and say why.
- Use ARM NEON where it helps (audio, vertex work, texture conversion), and measure before and after.
- Implement a "Togsvik" shader-aliasing filter only after you've confirmed what it is and that it suits the Vita's tile-based GPU. Keep its per-pixel cost low and avoid extra passes that flush tiles.

## Audio
- Audio must cost under 1 ms per frame. If it's more expensive, cut or redesign it and tell me.
- Use hardware H.264 + AAC for primary video and audio. For secondary audio or video that plays at the same time, use software H.264 + AAC only for that stream. Never switch codecs for the main stream.

## Delta time and testing
- Use delta time for all time-dependent systems, and keep its overhead negligible.
- Test the whole game, not just the title screen: slowdowns, broken physics, interactables that stop working, diverging state, and any logic that behaves differently at different frame rates. Compare against the original where possible.
- Save static frames as PNG or RAW and motion as GIF so you can check them.

## Logging
Every performance or error log line must say what is bound and what is not, in brackets:
- [CPU-bound], [GPU-bound], [VMEM-bound], [RAM-bound], or [bandwidth-bound]
- The specific cause: main-thread stall, improper multithreading, one core doing all the work, GPU throughput limit from precision or shader count, fill-rate limit, RAM or VMEM exhaustion, memory spill, memory-pressure stall, and so on.

## How we work together
- After each build, deploy it through the bridge, take a screenshot, and tell me in one or two sentences what you see and whether it hit the targets.
- When I describe a symptom, diagnose it first in plain language, then propose a fix, then rebuild and retest. Don't just guess and change things.
- Keep a running list of what's been verified on hardware and what hasn't. Don't call anything "working" unless you've seen it work on the Vita.
- Be honest. If the game can't reach its budget on Vita hardware, say so and show the numbers.
```

---

## Reglas comunes de VitaComun (resumen; el detalle está en `conocimiento/`)

| Tema | Regla | Dónde |
|---|---|---|
| Idioma | Hablar en **español**, con palabras sencillas | [01](conocimiento/01_ARRANQUE_DE_PROYECTO.md) |
| Legalidad | Solo copias legales; guardar App ID, build y SHA-256 desde el día 1. **Nada del juego** (ni datos, ni código traducido) en git ni en un VPK público; las imágenes del port (icono, LiveArea) sí pueden ir | [01](conocimiento/01_ARRANQUE_DE_PROYECTO.md), [ESTRUCTURA_REPOS](guias/ESTRUCTURA_REPOS.md) |
| Conversión | **La conversión de archivos la hace el VPK o la propia Vita con los originales copiados tal cual** (caché en `ux0:data/<juego>/cache/`); nada de los datos convertido en el PC va a la Vita ni al VPK. Única excepción: el código traducido (VPK personal, no se publica) | [16](conocimiento/16_CONVERTIDOR_EN_PC.md) |
| Separación | Cada proyecto toca solo su carpeta; de los demás, solo se lee. Lo común va a `_VitaComun` | — |
| Prioridad | Estabilidad y juego 1:1 terminado antes que extras. 60 fps; 30 de dibujo solo con lógica a 60 | [01](conocimiento/01_ARRANQUE_DE_PROYECTO.md), [13](conocimiento/13_COMPARATIVA_DE_PROYECTOS.md) |
| Verdad | Nunca "funciona" sin verlo en la Vita. Lista ✅ consola · 🖥️ solo PC · ⬜ sin probar | [06](conocimiento/06_PRUEBAS_Y_VERIFICACION.md) |
| Permisos | Pedir permiso antes de descargar (nombre, origen, tamaño), antes de commit/push y antes de tocar `ur0:tai/config.txt` | [01](conocimiento/01_ARRANQUE_DE_PROYECTO.md) |
| Relojes | Los sube el usuario con PSVshell; avisar de calor y desgaste | [05](conocimiento/05_HARDWARE_Y_RENDIMIENTO.md) |
| Consolas | Tomar turno antes en el repo privado `VitaTurnos` y reservar también aquí (`herramientas/vita/vita_reserva.sh`), ver [TURNOS](guias/TURNOS_DE_VITAS.md), un solo cliente del agente a la vez, `system snapshot` (IP y `foreground`) antes de instalar | [07](conocimiento/07_VITA_AGENT_RAPIDO.md) |
| Pruebas | Arnés de PC primero; huellas deterministas para cada optimización; las herramientas de prueba no se tiran (acaban en el menú de trucos) | [06](conocimiento/06_PRUEBAS_Y_VERIFICACION.md) |
| Publicar | Decidir al empezar qué se podrá publicar (convertidor en PC); VPK público solo con el motor; correo *noreply*; README bilingüe | [16](conocimiento/16_CONVERTIDOR_EN_PC.md), [08](conocimiento/08_EXPORTAR_Y_PUBLICAR.md) |
| Fuentes | Menú MODS con fuentes OFL de `recursos/fuentes/` (obligatorio en ports nuevos) | [14](conocimiento/14_FUENTES_EN_MODS.md) |
| Pantalla y controles | Resolución fija, sin opciones de pantalla; controles y avisos con los botones de la Vita, imágenes rehechas y sin otros mandos; táctil y giro según el juego, cada uno con su ajuste para apagarlo | [38](conocimiento/38_PANTALLA_FIJA_CONTROLES_Y_BOTONES.md) |
| Docs vivos | `docs/ROADMAP.md` con "Qué falta" (IA / usuario / abierto), `TESTING.md`, `VIABILIDAD.md` | [01](conocimiento/01_ARRANQUE_DE_PROYECTO.md) |

## Elegir el camino según el motor

| El juego es… | Camino que ya funcionó | Herramienta de VitaComun |
|---|---|---|
| GameMaker con bytecode | Runner propio en C++ + AOT (Valdis, Aquatic, Sea Salt, 12B6) | UTMT; ver [04](conocimiento/04_RUNNER_Y_AOT.md) |
| GameMaker YYC | Ruta mixta (Momodora) o ejecutable entero traducido (Rivals) | [12](conocimiento/12_LECCIONES_MOMODORA.md) |
| Ejecutable nativo x86 (32 bits) | Recompilación estática x86 → C (Rivals, Touhou 12.3) | — |
| Ejecutable nativo **x86-64** (Chowdren, C++ propio) | Recompilación estática x86-64 → C con punteros de 32 bits (ESA) | [herramientas/recomp_x64/](herramientas/recomp_x64/LEEME.md) |
| Flash / AS3 | Traductor AS3 → C++ (NEO Scavenger) | `herramientas/flash/` |
| XNA / C#, Unity con datos legibles | Motor propio por datos (Transistor, Dungeon Deathball) | [19](conocimiento/19_LECCIONES_TRANSISTORVITA.md) |
| Ya existe un motor limpio (port de PSP, código abierto) | Backend Vita sobre ese motor (FTL) | [17](conocimiento/17_LECCIONES_FTLVITA.md) |
| Godot | Núcleo portable en C++17 sin Godot (YOMI Hustle, en estudio) | — |

## Trabajar en varios PC

**Regla: los cambios a VitaComun se SUMAN, nunca se pisan.** Lo que añade un PC o un proyecto no puede borrar ni
reemplazar lo que añadió otro. Cada cambio nuevo se suma a lo que ya hay en GitHub.

- **Desde un clon de git** (`_VitaComun` es el propio repositorio): `git pull` antes de tocar nada; después
  `git add`, commit y `git pull --rebase` antes del `git push`. Si hay conflicto, se juntan las dos versiones a mano
  (nunca `--ours`/`--theirs` a ciegas, nunca `push --force`).
- **Desde una carpeta copiada** (`D:\Proyectos\_VitaComun` + `herramientas/sincronizar_repo.py`, también con el
  gancho `--auto`): el script **suma** desde el 18-12-2026. Base = última sincronización de ese PC
  (`.ultimo_sync_commit`). Por archivo: cambió solo en local → se sube; cambió solo en GitHub → se baja a la carpeta
  local; cambió en los dos → `git merge-file` a tres bandas; si choca, se deja la versión de GitHub y la mezcla en
  `<archivo>.conflicto` para juntarla a mano; está en GitHub y no en local → se baja (no se borra nunca). Del README
  del repo solo se añaden los documentos nuevos. Los textos se comparan con LF (la carpeta de Windows puede tener CRLF).
- **Borrar un archivo** de VitaComun es una decisión explícita del usuario: se borra en el clon de git con un commit
  que lo diga, nunca porque falte en una carpeta.
- Si un PC usa todavía la versión vieja del script (antes del 18-12-2026), en su siguiente sincronización borra lo de
  los demás: actualizar primero el script (`git pull` del repo y copiar `herramientas/sincronizar_repo.py`).
