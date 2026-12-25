# Recompilador estático x86-64 → C (PE de Windows → PS Vita)

Nació en **EnviromentalStationAlphaVita** (Chowdren, C++ compilado con MSVC para x86-64). Sirve para cualquier `.exe` de Windows de 64 bits cuyo código haya que llevar a la Vita (ARMv7, 32 bits) sin el código fuente. Solo es la herramienta: **todo lo que genera deriva del juego** y se queda en `work/` (o en WSL), nunca en git.

| Archivo | Qué hace |
|---|---|
| `x64pe.py` | Lee el PE: secciones, relocalizaciones DIR64, `.pdata` (con fragmentos encadenados) e importaciones; `parse_dis` lee el desensamblado de objdump (varios archivos separados por comas: los últimos mandan en sus rangos) |
| `x64funcs.py` | Lista de funciones: raíces de `.pdata`, destinos de `call`, punteros con relocalización, `lea` a código y saltos de cola fuera de `.pdata` |
| `x64c.py` | El traductor: `x64c.py EXE DIS FUNCS SALIDA [muestra\|-] [repl.tsv]` → `out/*.c`, `protos.h`, `dispatch_tab.c`, `imp_stubs.c` |
| `x64opt.py`, `x64c_defs.py` | Optimizador entre funciones que usa `x64c.py` y tablas comunes (22-12-2026) |
| `x64rt.h` | Cabecera de tiempo de ejecución que incluye el C generado (registros volátiles por hilo, accesos a memoria, SSE, MUL/DIV de 128 bits, atómicos) |
| `fuzz_x64.py` | Banco de pruebas: ejecuta cada instrucción en x86 nativo y traducida, y compara registros, memoria y flags |

## Modelo
- La imagen se carga en `g_image[]`; un puntero del juego es un puntero de la Vita de 32 bits extendido a 64, y las direcciones se calculan en 32 bits.
- ABI Win64: `rcx, rdx, r8, r9` y `rsp` (32 bits) son parámetros y vuelve `rax`. Los registros que conserva quien es llamado son locales de C. `xmm0-5`, `rax/r10/r11` de entrada y `mxcsr` van en un `cpu_t` **por hilo** (en la Vita, en `r9` con `-ffixed-r9`). Con un estado global compartido, los hilos se pisan.
- Los flags solo se calculan donde algún camino los lee (análisis de vida). Las llamadas indirectas pasan por `x64_dispatch` (búsqueda binaria + caché por hilo). Los `switch` se reconstruyen desde las tablas de saltos.
- Las importaciones de Windows se convierten en `imp_<DLL>_<función>()` (stubs débiles que avisan si faltan). `repl.tsv` sustituye funciones (`rva → NATIVA`) o las engancha (`rva hook:NOMBRE`, el original queda como `F_<rva>_orig`).

## Optimización entre funciones (22-12-2026)
- Cada función recibe solo los argumentos que lee (`G_<rva>`); `F_<rva>` queda como envoltorio genérico para llamadas indirectas, ganchos y capa nativa. Además: `xmm0-5` en variables locales, sin guardados de entrada inútiles, copias de 16 bytes con NEON y solo los flags que se leen.
- Lee `IMP(...)`/`SDLN(...)` de la capa nativa para saber qué argumentos usa cada una: poner su carpeta en `X64_RUNTIME` (por defecto, `../runtime`). Sin ella funciona, pero supone que las usan todos. `X64_GENERICO=1` desactiva las firmas propias.
- En ESA: código ARM **−23 %**, traducir pasa de 7,5 min a ~1 min. ✅ En la Vita (333 MHz) la sala con más carga pasa de 43,0 a 46,6 fps y el hilo principal baja del 87 % al 80 %.
- Trampas: `__guard_dispatch_icall` (`jmp rax`) recibe el destino en `rax`, fuera del ABI, y a veces se llama con su puntero ya en un registro; y `movaps xmm6, xmm0` tiene que contar como lectura de `xmm0`.
- El banco de instrucciones no ve esos fallos entre funciones. Para eso, comparar la traducción vieja y la nueva en el PC con reloj simulado y la huella de todo lo que se dibuja (`tools/comparar_pc.sh` del proyecto ESA).
- **Si sobra CPU y no llega a 60 fps**, mirar el limitador del propio juego: el de Chowdren calcula el plazo desde que despierta y, sumado al vsync, se quedaba en 57–58 fps. Quitar esa espera cuando la escena va a 60 dio 59–60 fps.

## Receta
```bash
objdump -d -M intel --no-show-raw-insn juego.exe > dis.txt       # en WSL
python3 x64funcs.py juego.exe dis.txt funcs.tsv
python3 x64c.py juego.exe dis.txt funcs.tsv out - repl.tsv
python3 fuzz_x64.py juego.exe dis.txt funcs.tsv fz 25               # banco; se reparte con PARTE=i TOTAL=n SEMILLA=s
```
- Si objdump se desalinea tras datos dentro de `.text`, volver a desensamblar esos rangos y pasarlos como segundo archivo (`dis.txt,dis_fix.txt`).
- Probar primero en un arnés de PC de 32 bits (`-m32 -msse2 -mfpmath=sse`: sin SSE, la precisión extra del x87 rompe stb_vorbis y otros cálculos).
- Errores ya vistos y su arreglo: los flags de `imul`, los desplazamientos de 32 bits que deben poner a cero la mitad alta, el OF de `rcl/rcr`, el contador de `psrl*` que se satura, `gs:` absoluto, `lea` con registros de 32 bits, `rex.W jmp` y los nops `data16`.

Detalle completo, capa de Windows (KERNEL32, D3D9 falso, XAudio2, SDL) y cifras: `docs/TRADUCTOR.md` y `docs/RUNTIME.md` del proyecto ESA.
