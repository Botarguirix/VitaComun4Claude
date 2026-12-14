# 02 · Preparar el PC y compilar

La instalación paso a paso está en [../guias/INSTALAR_PC_NUEVO_VALDIS.md](../guias/INSTALAR_PC_NUEVO_VALDIS.md) y el resumen en [../ENTORNO.md](../ENTORNO.md). Aquí va lo práctico.

## Comprobación rápida (2 minutos, antes de instalar nada)
Muchas veces ya está casi todo. Verificar:
```powershell
Get-Command git, py, winget; Test-Path C:\msys64\ucrt64\bin\gcc.exe; Test-Path C:\vitasdk\bin; wsl.exe -l -v
```
```bash
ls /c/vitasdk/arm-vita-eabi/lib | grep -cE "^lib(vitaGL|vitashark|mathneon|SceShaccCgExt|SceShaccCg_stub|vorbisfile|vorbis|ogg|z|taihen_stub)\.a$"   # 10
```
Y el juego: `appmanifest_<AppID>.acf` (buildid) y `sha256sum` del archivo de datos.

## Entornos
| Para | Antes de compilar (Git Bash) |
|---|---|
| PC | `export PATH=/c/msys64/ucrt64/bin:$PATH` |
| Vita | `export VITASDK=/c/vitasdk PATH=/c/vitasdk/bin:/c/msys64/ucrt64/bin:$PATH` |

Sin el PATH de MSYS2 los ejecutables salen sin imprimir nada (faltan DLL). `VITASDK` puede no estar definida en las terminales de la IA: exportarla siempre.

## Compilar (Valdis, como ejemplo)
```bash
# PC: runner y herramientas
cmake -S runner -B build/pc -G Ninja && cmake --build build/pc
# VPK público (solo motor)
cmake -S runner -B build/vita_noaot -G Ninja -DCMAKE_TOOLCHAIN_FILE=$VITASDK/share/vita.toolchain.cmake -DVS_AOT=OFF && cmake --build build/vita_noaot
# VPK personal rápido (AOT), un solo comando desde la copia del juego
tools/build_aot_vpk.sh "C:/Program Files (x86)/Steam/steamapps/common/<juego>" -j 8
```
- Primera compilación AOT: **~30–35 min** (PC de 8 hilos). Si solo cambian `.cpp` del motor, es de pocos minutos.
- **Cambiar una cabecera que incluye el código generado** (`runtime.h`, `aot_rt.h`) recompila todo el AOT. Truco: para un contador o un gancho nuevo, definirlo en un `.cpp` y declararlo `extern` donde se use.

## Compilaciones largas con la IA
- Lanzarlas **en segundo plano**, con salida a un archivo y `echo EXIT=$?` al final.
- Mantener el PC despierto. Una vez se cortó (reinicio o suspensión): el registro termina **sin línea `EXIT`** y sin errores. Ninja continúa donde se quedó.
- Verificar siempre el resultado: que exista el VPK, tamaño y SHA-256.
- En cadenas `a && b && echo OK`, si no aparece el `OK`, **la compilación falló y las pruebas usan el binario viejo**.
