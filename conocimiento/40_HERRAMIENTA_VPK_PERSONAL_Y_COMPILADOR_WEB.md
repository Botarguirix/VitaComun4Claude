# 40 · Herramienta del VPK personal: lo aprendido y un compilador que corre en el navegador (Joylancer)

29-12-2026. Port GameMaker Studio 1 con motor propio; VPK público de solo motor y VPK personal con las 5631 rutinas del juego traducidas a C++. Complementa la [35](35_HERRAMIENTA_DEL_VPK_PERSONAL.md). Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ sin confirmar.

## 1. Probar la herramienta en una copia limpia (antes de publicar)
Desde la carpeta de trabajo parecía funcionar. En una copia limpia falló dos veces 🖥️:
- El convertidor no creaba una subcarpeta de salida (`snd/`) porque en la carpeta de siempre ya existía.
- La vitaGL del VitaSDK no valía: el motor usa funciones de una versión concreta que estaba compilada aparte, en `work/`. La herramienta tiene que descargarla, compilarla **y copiar su `vitaGL.h`** donde la busca CMake.

## 2. Publicar sin el código rehecho a mano
- Las rutinas del juego rehechas a mano van a una carpeta ignorada (`privado/`) que se incluye con una opción de CMake **apagada por defecto**; sin ella se compila una función vacía.
- Comprobar que la versión sin ellas hace lo mismo (huellas de estado) y **volver a medirla**: aquí una fase bajó de 52 a 40 fps ✅.
- Si ya estaban en el historial de git: renombrar el repositorio a `-privado` y crear uno nuevo con un solo commit. No hace falta borrar ni forzar nada.

## 3. Tiempo de compilar el código traducido
11 archivos de ~1,5 MB de C++ con `-O3`, en un PC de 8 hilos y 11,7 GB 🖥️:
- Ninja con 10 a la vez: ~66 min en total; cada archivo tarda ~3400 s.
- El mismo archivo compilado solo: 540 s. Uno de 445 KB, 68 s.
- En paralelo se sigue ganando frente a uno a uno, pero cada uno va 6 veces más lento. ⚠️ Probar con `-j4`: no medido.

## 4. Compilador de Vita dentro del navegador
[xob0t/radical](https://github.com/xob0t/radical) (MIT), release `aot-toolchain-v2`, usado por [rubinite-radical](https://github.com/xob0t/rubinite-radical) para que cada persona fabrique su VPK desde una página web, sin instalar nada. Lo genérico: `llvm.wasm` (clang + ld.lld para ARM), `vita-elf-create.wasm`, cabeceras y bibliotecas básicas, y en `tools/web-builder/` el enlazado y el empaquetado (`aot_compile.js`, `fself.js`).

Prueba hecha: dos archivos de nuestro juego compilados en el navegador de la app de escritorio, con un WASI mínimo propio 🖥️:

| Archivo C++ | Navegador (clang, `-O3`) | Este PC (GCC, `-O3`) |
|---|---|---|
| 445 KB | 36 s, objeto de 729 KB, 153 MB de memoria | 68 s, 457 KB |
| 1,5 MB | 185 s, objeto de 2,6 MB, 534 MB de memoria | 540 s, 2,3 MB |

### La cadena entera, probada ✅
- **Las 5631 rutinas** (13 archivos, ~17 MB de C++) compiladas en el navegador con **3 trabajos a la vez: 12,7 min**, hasta 720 MB de memoria cada uno. El mismo trabajo con GCC y 10 a la vez en este PC: ~66 min.
- El motor se compiló aparte con GCC (VitaSDK) y **`ld.lld` en el navegador lo unió** con lo de clang en 1 s. Mismo ABI: `-mfloat-abi hard -fshort-enums -femulated-tls`, cabeceras libstdc++ 15.2.0 en los dos.
- Se usó su `vita_lld.ld` con `--defsym=__sce_headroom=0x2000`, nuestros `crt*.o` y bibliotecas del VitaSDK, y `-lpthread` con `--whole-archive`. `vita-elf-create.wasm` convierte el ELF sin errores.
- Arranca en Vita3K y en la consola. En 8 fases (444/222, pulsaciones al azar) 60 casi siempre, **peor tramo 53,5**; con GCC, 56.
- ⚠️ Falta probar en el navegador el último empaquetado (fself y VPK: su `fself.js`); aquí se hizo con `vita-make-fself` del PC. No probado como página web publicada ni en PC con menos memoria.
- Para hacerlo público: el motor precompilado y las bibliotecas se pueden servir desde la página; lo traducido sale de la copia de cada persona y no se sube.

- `clang` necesita un número de archivo (inode) distinto por cada cabecera en el WASI; si se repite, se salta cabeceras.

## 5. Velocidad (mismo port)
- Traducir todas las rutinas al cargar (1,9 s, +11 MB) quitó los tirones de la traducción perezosa ✅.
- PGO en la Vita con `-fprofile-arcs -fprofile-info-section`: solo motor de 30–59 a 60 casi siempre ✅. La versión que graba arranca muy lenta: esperar de sobra.
