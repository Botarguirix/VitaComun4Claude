# Entorno de trabajo (PC con Windows + PS Vita)

Resumen probado en noviembre de 2026. La guía larga original está en [guias/INSTALAR_PC_NUEVO_VALDIS.md](guias/INSTALAR_PC_NUEVO_VALDIS.md).

## PC
| Pieza | Cómo | Comprobar |
|---|---|---|
| Git, Python 3.12, MSYS2 | `winget install` (Git.Git, Python.Python.3.12, MSYS2.MSYS2) | `git --version`, `py -3.12 --version` |
| Compilador de PC | MSYS2 UCRT64: `gcc cmake ninja SDL2 zlib libogg libvorbis` | `C:/msys64/ucrt64/bin/gcc --version` |
| VitaSDK | `vdpm` → `bootstrap-vitasdk.sh` + `install-all.sh` (en MSYS2) | 10 librerías: vitaGL, vitashark, mathneon, SceShaccCgExt... |
| Extras del agente | `vdpm install mbedtls libk` (en MSYS2) | `ls C:/vitasdk/arm-vita-eabi/lib | grep -E "mbed|libk"` |
| WSL + Ubuntu | PowerShell admin: `wsl --install -d Ubuntu` (si pide el componente: `wsl --install --no-distribution`), reiniciar y crear usuario | `wsl -l -v` |
| Java portable (para JPEXS) | Temurin JRE 17 zip, descomprimir en `tools/jre` | — |
| JPEXS (juegos Flash) | `ffdec_x.zip` portable; desofuscar con `-deobfuscate max` antes de exportar | — |

Notas: desde Git Bash, `wsl.exe` puede no devolver salida; usar PowerShell (`Start-Job` con tiempo límite) o `wsl.exe -d Ubuntu --cd ~ -e ...`.

## Vita (con HENkaku/Ensō)
1. Copiar a `ur0:tai/`: `DMR.skprx`, `CapUnlocker.skprx`, `PSVshell.skprx`, `vita_agent_kernel.skprx`, `vita_agent_loader.suprx`, `vita_agent_shell.suprx`.
2. El **usuario** edita `ur0:tai/config.txt` (copia de seguridad antes): kernel en `*KERNEL`, loader en `*main`. Reiniciar.
3. `libshacccg.suprx` en `ur0:data/` (extraer con ShaRKBR33D): obligatorio para vitaGL.
4. Relojes con PSVshell (los sube el usuario).

## Agente (control de la Vita desde el PC)
1. Compilar el plugin de vita-agent-use (commit `ae140b9`) con `-DVAU_MBEDTLS_SOURCE=<mbedtls-3.6.7>`; si `vita-elf-create` cae, usar `-DCMAKE_C_FLAGS_RELEASE="-O2 -DNDEBUG"`; compilar antes el objetivo `vau_stubs`.
2. En WSL: `herramientas/vita/setup_wsl_agent.sh` (copia el cliente, crea el venv con `cryptography` y `~/wsl-agent.sh`). El cliente usa `fcntl`: **no funciona en Windows nativo**.
3. VitaShell → SELECT (FTP en `IP:1337`), misma subred que el PC; `bootstrap_noninteractive.py <ip> ~/vita-agent-config Claude`.
4. `~/wsl-agent.sh session pair` → el usuario toca OK en la Vita.
5. Comprobar: `system snapshot` (plugins cargados) y `screen capture`.
6. Desplegar builds: `herramientas/vita/deploy_port.sh <vpk> <etiqueta> [segundos]`.

## Problemas conocidos y solución
| Síntoma | Causa | Solución |
|---|---|---|
| `vita-elf-create` 0xC0000374 | Segmento de código justo por debajo de 1 MiB (ver `-v`) | relleno usado (`volatile`) para pasar de 1 MiB, o `-O2` |
| `make: no se reconoce` al compilar el agente | Falta `make` en PATH | Añadir `C:/msys64/usr/bin` |
| `vdpm: VITASDK must be an absolute...` | Lanzado desde Git Bash | Lanzar en `C:/msys64/usr/bin/bash -lc` |
| `wsl` responde «requiere el componente opcional» | WSL sin activar | `wsl --install --no-distribution` + reiniciar |
| El agente no conecta (timeout) | PC y Vita en subredes distintas | Conectar la Vita al Wi-Fi del router principal |
| Ejecutable de PC sale sin imprimir nada (rc 127) | Falta una DLL (zlib, SDL2...) | Ejecutar con `C:/msys64/ucrt64/bin` en el PATH |
