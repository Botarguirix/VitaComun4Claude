# Herramientas de todos los proyectos / Tools used in every project

*Español primero, English below.* Lista de lo que usamos en los ports a PS Vita (Valdis, Momodora, Aquatic, Rivals, NEO Scavenger, Sea Salt, FTLVita…).
Cómo instalarlo: [ENTORNO.md](ENTORNO.md). Cómo se usa el agente: [conocimiento/07_VITA_AGENT_RAPIDO.md](conocimiento/07_VITA_AGENT_RAPIDO.md).
Leyenda: ★ imprescindible en todos · ○ solo según el proyecto.

---

## Español

### 1. PC (Windows 10/11)
| Herramienta | Para qué | |
|---|---|---|
| **Git** + **GitHub CLI (`gh`)** | Control de versiones, push, releases | ★ |
| **Python 3.10–3.12** (+ **Pillow**, numpy) | Conversores de datos, LiveArea, mapas de controles, scripts de prueba | ★ |
| **MSYS2 UCRT64** (`gcc`, `cmake`, `ninja`, `make`, SDL2, zlib, libogg, libvorbis) | Compilar la versión de PC y las herramientas; su `bin` debe estar en el PATH o los `.exe` salen mudos (faltan DLL) | ★ |
| **CMake** + **Ninja** | Sistema de compilación de todos los proyectos | ★ |
| **VitaSDK** (`C:\vitasdk`, instalado con **vdpm**) | Compilador ARM, `vita-elf-create`, `vita-make-fself`, `vita-mksfoex`, `vita-pack-vpk`, `vita-parse-core`, `arm-vita-eabi-addr2line` | ★ |
| **vitaGL** y librerías de vdpm (vitashark, mathneon, SceShaccCgExt, mbedtls, libk, vorbis/ogg, zlib, taihen_stub) | Gráficos OpenGL de función fija, shaders, audio, plugins | ★ |
| **WSL + Ubuntu** | Aquí vive el cliente de vita-agent (usa `fcntl`, no va en Windows nativo) y scripts bash | ★ |
| **PowerShell** y **Git Bash** | Terminales; en Git Bash `wsl.exe` puede no devolver salida (usar PowerShell o `wsl.exe -d Ubuntu -e …`) | ★ |
| **Claude Code** (app de escritorio) | La IA que escribe código, compila, prueba en la Vita y documenta; subagentes, navegador integrado, monitor de procesos largos | ★ |
| Java portable (Temurin 17) | Ejecutar JPEXS | ○ Flash |
| **JPEXS Free Flash Decompiler** (`ffdec`) | Extraer y decompilar SWF/AS3 (con `-deobfuscate max`) | ○ NEO Scavenger |
| **UndertaleModTool CLI** (UTMT 0.9.2.0) | Volcar `data.win` de GameMaker (GML, sprites, salas) | ○ GameMaker |
| **Ghidra 12.2** (Java 21 o más) | Desensamblar y decompilar binarios nativos (exe x64 de .NET AOT/CoreRT, ELF, `.so` de Android): funciones, tipos, referencias cruzadas. Sin ventana: `support\analyzeHeadless.bat <carpeta_proyecto> <nombre> -import <binario> -postScript <script>`; proyecto de Ghidra en `work/`, nunca en el repo | ○ binarios nativos (Carrion) |
| **ffmpeg** | Convertir audio y vídeo | ○ |
| Visor/compresores: 7-Zip, `unzip` | Abrir VPK (son ZIP), paquetes del juego | ○ |

### 2. Consola (PS Vita con HENkaku / Ensō)
| Herramienta | Para qué |
|---|---|
| **VitaShell** | Copiar archivos por USB/FTP (puerto 1337, SELECT), instalar VPK |
| **libshacccg.suprx** (`ur0:data/`, extraído con **ShaRKBR33D**) | Compilador de shaders; obligatorio para vitaGL |
| **PSVshell** (`PSVshell.skprx`) | Subir relojes CPU/GPU, ver rendimiento (lo activa el usuario) |
| **DMR.skprx**, **CapUnlocker.skprx** | Memoria extra y capturas, según el juego |
| **taiHEN** (`ur0:tai/config.txt`) | Carga de plugins. **Solo lo edita el usuario**, con copia de seguridad |
| **Plugins de vita-agent**: `vita_agent_kernel.skprx`, `vita_agent_loader.suprx`, `vita_agent_shell.suprx` | Dejan que la IA maneje la consola |
| Volcados `psp2core-*.psp2dmp` (`ux0:data`) | Análisis de cierres con `vita-parse-core` y `addr2line` (la base del módulo cambia en cada arranque) |

### 3. vita-agent (controlar la Vita desde el PC)
| Pieza | Detalle |
|---|---|
| Cliente | `vita-agent-use` en WSL, lanzadores `~/wsl-agent-<proyecto>.sh` (uno por consola) |
| Emparejar | VitaShell → FTP → `bootstrap_noninteractive.py` → `session pair` → el usuario pulsa **OK** |
| Órdenes | `system snapshot`, `app install/launch/close`, `screen capture`, `input submit`, `fs list/upload/download/move/trash` |
| Reglas | Un solo cliente a la vez; reservar la consola antes (`vita_reserva.sh`); rutas absolutas `/mnt/...`; nunca `fs trash` sobre rutas reutilizadas; un `fs upload` sobre un archivo existente no surte efecto (subir con otro nombre y `fs move`); ocultar IMEI y MAC |
| Truco | Con un diálogo del sistema abierto (teclado, etc.) `screen capture` da `frame_unavailable`: es normal |

### 4. Scripts propios de `_VitaComun/herramientas/`
| Script | Función |
|---|---|
| `vita/deploy_port.sh` | Subir VPK, instalar, lanzar, capturar y recoger el log |
| `vita/vita_pasos.sh` | Pulsaciones, esperas y capturas en una orden |
| `vita/vita_reserva.sh` | Reservar (`tomar`) y liberar una consola compartida |
| `vita/setup_wsl_agent.sh`, `bootstrap_noninteractive.py` | Montar el agente en WSL y emparejar |
| `vita/mkpak2.py` | Paquete de texturas NSVPAK02 |
| `vita/modmgr.h` | Gestor de mods (ZIP, validación) |
| `flash/as3cpp/`, `flash/runtime/`, `extract_fonts.py`, `fix_decomp.py` | Traductor AS3 → C++17 y runtime para juegos Flash |
| `convertidor/ejemplo_momodora/` | Convertidor de doble clic (`CONVERTIR.bat`) |
| `convertidor/cab_lzx/` | Saca archivos del CAB con LZX que llevan dentro los `.exe` de GameMaker; en PC y en la Vita (Aquatic) |
| `recursos/fuentes/` | 15 fuentes OFL para el menú MODS |
| `nuevo_proyecto.sh` + `plantilla_proyecto/` | Crea un port nuevo con la estructura común, `local.env`, agente en WSL y reserva de consola. Prompt de arranque: [PROMPT_INICIO.md](PROMPT_INICIO.md) |
| `recomp_x64/` | Recompilador estático x86-64 → C para `.exe` de Windows de 64 bits (ESA): [LEEME](herramientas/recomp_x64/LEEME.md) |

### 5. Código y librerías que se reutilizan
- **stb_truetype**, **stb_vorbis**, **stb_image** (dominio público): fuentes TTF, audio Ogg, imágenes.
- **zlib**, **LZ4**: compresión de datos y texturas.
- **mbedtls**: cifrado del agente.
- **Pillow**: PNG de LiveArea (**8 bits con paleta**), mapas de controles (`make_controls.py`), conversión de arte.
- Cada proyecto lleva sus propios scripts en `tools/` (conversores, `make_livearea.py`, `make_controls.py`, `va.sh`, `vita_core.py`…).

### 6. Por proyecto (lo distinto)
| Proyecto | Motor / herramientas propias |
|---|---|
| Valdis Story, Momodora, Aquatic, Sea Salt, 12B6 | GameMaker: UTMT para volcar; runner propio en C++ + AOT (código nativo) |
| Rivals of Aether, Touhou Luna Nights | GameMaker YYC: ejecutable traducido entero + runtime nativo |
| NEO Scavenger | Flash: JPEXS + `as3cpp` (AS3 → C++) |
| **FTLVita** | Motor limpio de PSP (**ftl-psp**, de Monk1mmmmm): backend Vita en C++, conversor Python (`convert.py --hd`), script de enlace propio (`ld --verbose` → `vita_gap.ld`) |
| **Environmental Station Alpha** | Chowdren (MMF2 → C++ x86-64, SDL2 + D3D9 + XAudio2): `recomp_x64/` (x86-64 → C), objdump en WSL, Ghidra opcional; capa propia de KERNEL32, D3D9 falso sobre vitaGL, XAudio2 sobre sceAudioOut |
| **12 is Better Than 6** | GameMaker 1.4 bytecode 16: motor copiado de Sea Salt, UTMT, `vpk_personal.py`, `extract_exe_icon.py` |
| **Sea Salt** | GameMaker 2 bytecode 17: runner propio + código nativo, UTMT, `convertir.py`, `shaders_vita.py` |
| **Dungeon Deathball (DDVita)** | Unity (datos legibles): motor propio en C++17 que lee `*_Data/` y `UnityPlayer.dll` en la consola |
| **ShotgunK (ShotKVita / ShotgunK2Vita)** | Runtime C + Lua/LuaJIT, CMake, Vita3K para pruebas, iteraciones versionadas (`artifacts/iterations/`) |
| **Touhou 12.3 (Touhou123Vita)** | Recompilación estática x86 32 bits → C (`recomp/`), trabajo repartido con Codex (`AGENTS.md`) |
| **YOMI Hustle (YOMIHVita)** | Godot: núcleo portable C++17 sin Godot (FixedMath), pruebas *golden*, Claude + Codex por ramas |
| **Valdis Story** | GameMaker 1.x bytecode: runner propio + AOT (`vsconv`, `vsaot`) |
| **Rivals of Aether** | GameMaker 2.2 YYC: ejecutable entero traducido x86 → C + runtime nativo; UTMT CLI en `tools/utmt_cli/` |

### 7. Publicar
`gh release create …` (VPK sin datos ni arte del juego), README bilingüe con `docs/controls.png`, `.gitignore` para `local/`, `build/`, `*.PAK`. Ver [guias/ESTRUCTURA_REPOS.md](guias/ESTRUCTURA_REPOS.md).

---

## English

*A list of what we use in the PS Vita ports (Valdis, Momodora, Aquatic, Rivals, NEO Scavenger, Sea Salt, FTLVita…).*
Install notes: [ENTORNO.md](ENTORNO.md) (Spanish). Agent usage: [conocimiento/07_VITA_AGENT_RAPIDO.md](conocimiento/07_VITA_AGENT_RAPIDO.md).
Legend: ★ essential in every project · ○ only for some projects.

### 1. PC (Windows 10/11)
| Tool | Used for | |
|---|---|---|
| **Git** + **GitHub CLI (`gh`)** | Version control, pushes, releases | ★ |
| **Python 3.10–3.12** (+ **Pillow**, numpy) | Data converters, LiveArea art, control maps, test scripts | ★ |
| **MSYS2 UCRT64** (`gcc`, `cmake`, `ninja`, `make`, SDL2, zlib, libogg, libvorbis) | Building the PC version and tools; its `bin` must be on PATH or the `.exe` files print nothing (missing DLLs) | ★ |
| **CMake** + **Ninja** | Build system for every project | ★ |
| **VitaSDK** (`C:\vitasdk`, installed with **vdpm**) | ARM compiler, `vita-elf-create`, `vita-make-fself`, `vita-mksfoex`, `vita-pack-vpk`, `vita-parse-core`, `arm-vita-eabi-addr2line` | ★ |
| **vitaGL** and vdpm libraries (vitashark, mathneon, SceShaccCgExt, mbedtls, libk, vorbis/ogg, zlib, taihen_stub) | Fixed-function OpenGL, shaders, audio, plugins | ★ |
| **WSL + Ubuntu** | Hosts the vita-agent client (it uses `fcntl`, so no native Windows) and bash scripts | ★ |
| **PowerShell** and **Git Bash** | Shells; from Git Bash `wsl.exe` may return nothing (use PowerShell or `wsl.exe -d Ubuntu -e …`) | ★ |
| **Claude Code** (desktop app) | The AI that writes code, builds, tests on the Vita and writes docs; subagents, built-in browser, long-process monitor | ★ |
| Portable Java (Temurin 17) | Runs JPEXS | ○ Flash |
| **JPEXS Free Flash Decompiler** (`ffdec`) | Extract and decompile SWF/AS3 (with `-deobfuscate max`) | ○ NEO Scavenger |
| **UndertaleModTool CLI** (UTMT 0.9.2.0) | Dump GameMaker `data.win` (GML, sprites, rooms) | ○ GameMaker |
| **Ghidra 12.2** (Java 21+) | Disassemble and decompile native binaries (.NET AOT/CoreRT x64 exe, ELF, Android `.so`): functions, types, cross-references. Headless: `support\analyzeHeadless.bat <project_dir> <name> -import <binary> -postScript <script>`; keep the Ghidra project in `work/`, never in the repo | ○ native binaries (Carrion) |
| **ffmpeg** | Audio and video conversion | ○ |
| 7-Zip, `unzip` | Open VPKs (they are ZIPs) and game packages | ○ |

### 2. Console (PS Vita with HENkaku / Ensō)
| Tool | Used for |
|---|---|
| **VitaShell** | Copy files over USB/FTP (port 1337, SELECT), install VPKs |
| **libshacccg.suprx** (`ur0:data/`, extracted with **ShaRKBR33D**) | Shader compiler; required by vitaGL |
| **PSVshell** (`PSVshell.skprx`) | Raise CPU/GPU clocks, performance overlay (enabled by the user) |
| **DMR.skprx**, **CapUnlocker.skprx** | Extra memory and screenshots, depending on the game |
| **taiHEN** (`ur0:tai/config.txt`) | Plugin loading. **Only the user edits it**, after a backup |
| **vita-agent plugins**: `vita_agent_kernel.skprx`, `vita_agent_loader.suprx`, `vita_agent_shell.suprx` | Let the AI drive the console |
| `psp2core-*.psp2dmp` dumps (`ux0:data`) | Crash analysis with `vita-parse-core` and `addr2line` (the module base changes on every launch) |

### 3. vita-agent (driving the Vita from the PC)
| Piece | Detail |
|---|---|
| Client | `vita-agent-use` in WSL, launchers `~/wsl-agent-<project>.sh` (one per console) |
| Pairing | VitaShell → FTP → `bootstrap_noninteractive.py` → `session pair` → the user presses **OK** |
| Commands | `system snapshot`, `app install/launch/close`, `screen capture`, `input submit`, `fs list/upload/download/move/trash` |
| Rules | One client at a time; reserve the console first (`vita_reserva.sh`); absolute `/mnt/...` paths; never `fs trash` on reused paths; an `fs upload` over an existing file has no effect (upload under a new name, then `fs move`); hide IMEI and MAC |
| Tip | While a system dialog (keyboard, etc.) is open, `screen capture` returns `frame_unavailable`: that is normal |

### 4. Our scripts in `_VitaComun/herramientas/`
| Script | Function |
|---|---|
| `vita/deploy_port.sh` | Upload a VPK, install, launch, capture and fetch the log |
| `vita/vita_pasos.sh` | Button presses, waits and captures in one command |
| `vita/vita_reserva.sh` | Reserve (`tomar`) and release a shared console |
| `vita/setup_wsl_agent.sh`, `bootstrap_noninteractive.py` | Set up the agent in WSL and pair |
| `vita/mkpak2.py` | NSVPAK02 texture pack |
| `vita/modmgr.h` | Mod manager (ZIP, validation) |
| `flash/as3cpp/`, `flash/runtime/`, `extract_fonts.py`, `fix_decomp.py` | AS3 → C++17 translator and runtime for Flash games |
| `convertidor/ejemplo_momodora/` | Double-click converter (`CONVERTIR.bat`) |
| `convertidor/cab_lzx/` | Extracts files from the LZX CAB inside GameMaker `.exe` installers; on PC and on the Vita (Aquatic) |
| `recursos/fuentes/` | 15 OFL fonts for the MODS menu |
| `nuevo_proyecto.sh` + `plantilla_proyecto/` | Creates a new port with the shared layout, `local.env`, WSL agent and console reservation. Starting prompt: [PROMPT_INICIO.md](PROMPT_INICIO.md) |
| `recomp_x64/` | Static x86-64 → C recompiler for 64-bit Windows `.exe` files (ESA): [LEEME](herramientas/recomp_x64/LEEME.md) |

### 5. Reused code and libraries
- **stb_truetype**, **stb_vorbis**, **stb_image** (public domain): TTF fonts, Ogg audio, images.
- **zlib**, **LZ4**: data and texture compression.
- **mbedtls**: the agent's encryption.
- **Pillow**: LiveArea PNGs (**8-bit palette**), control maps (`make_controls.py`), art conversion.
- Each project keeps its own scripts in `tools/` (converters, `make_livearea.py`, `make_controls.py`, `va.sh`, `vita_core.py`…).

### 6. Per project (what differs)
| Project | Engine / specific tools |
|---|---|
| Valdis Story, Momodora, Aquatic, Sea Salt, 12B6 | GameMaker: UTMT dumps; own C++ runner + AOT (native code) |
| Rivals of Aether, Touhou Luna Nights | GameMaker YYC: whole executable translated + native runtime |
| NEO Scavenger | Flash: JPEXS + `as3cpp` (AS3 → C++) |
| **FTLVita** | Clean PSP engine (**ftl-psp** by Monk1mmmmm): C++ Vita backend, Python converter (`convert.py --hd`), custom link script (`ld --verbose` → `vita_gap.ld`) |
| **Environmental Station Alpha** | Chowdren (MMF2 → x86-64 C++, SDL2 + D3D9 + XAudio2): `recomp_x64/` (x86-64 → C), objdump in WSL, optional Ghidra; own KERNEL32 layer, fake D3D9 over vitaGL, XAudio2 over sceAudioOut |
| **12 is Better Than 6** | GameMaker 1.4 bytecode 16: engine copied from Sea Salt, UTMT |
| **Sea Salt** | GameMaker 2 bytecode 17: own runner + native code, UTMT |
| **Dungeon Deathball (DDVita)** | Unity (readable data): own C++17 engine reading `*_Data/` on the console |
| **ShotgunK** | C runtime + Lua/LuaJIT, CMake, Vita3K for tests |
| **Touhou 12.3** | Static x86 32-bit → C recompilation, shared with Codex |
| **YOMI Hustle** | Godot: portable C++17 core without Godot (FixedMath), golden tests |
| **Valdis Story** | GameMaker 1.x bytecode: own runner + AOT |
| **Rivals of Aether** | GameMaker 2.2 YYC: whole executable translated x86 → C + native runtime |

### 7. Publishing
`gh release create …` (VPK without game data or art), bilingual README with `docs/controls.png`, `.gitignore` for `local/`, `build/`, `*.PAK`. See [guias/ESTRUCTURA_REPOS.md](guias/ESTRUCTURA_REPOS.md).
