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
- Actualizado el 30-12-2026: el empaquetado en el navegador y la página entera ya están hechos y probados (sección 6).

- `clang` necesita un número de archivo (inode) distinto por cada cabecera en el WASI; si se repite, se salta cabeceras.

## 5. Velocidad (mismo port)
- Traducir todas las rutinas al cargar (1,9 s, +11 MB) quitó los tirones de la traducción perezosa ✅.
- PGO en la Vita con `-fprofile-arcs -fprofile-info-section`: solo motor de 30–59 a 60 casi siempre ✅. La versión que graba arranca muy lenta: esperar de sobra.

## 6. La página terminada (30-12-2026)
Publicada en [TJLLMTVita 0.2.0](https://github.com/Botarguirix/TJLLMTVita/releases/tag/v0.2.0); código en [`tools/web/`](https://github.com/Botarguirix/TJLLMTVita/tree/main/tools/web) y se puede copiar a otro port con motor propio. La persona elige `data.win` y guarda el VPK: comprobar SHA-256 → convertir → traducir → compilar → enlazar → fself → zip.

**Medido** (PC de 8 hilos y 11,7 GB): 13,5 min con el PC libre, 15,6 min con solo 2 GB libres 🖥️. En la consola, el VPK sacado por la página: 7 de 8 fases con peor tramo 54–60; una bajó a 48,7 en una de tres pasadas ✅ (444/222, pulsaciones al azar).

**Cómo está hecha**
- Las herramientas propias (conversor y traductor en C++) se compilan a wasm con [WASI SDK](https://github.com/WebAssembly/wasi-sdk) (`--target=wasm32-wasip1 -fno-exceptions`, `-z stack-size=8388608`, `--max-memory=2147483648`) y corren con un WASI en memoria de menos de 100 líneas (`wasi.js`). Traducir tarda ~1 s.
- El motor va **precompilado** (objetos y bibliotecas); en el navegador solo se compila lo que sale de la copia de cada persona.
- El compilador (~23 MB) **no se redistribuye**: el lanzador (`abrir.py`) lo baja de la release de radical y comprueba su SHA-256. El zip propio queda en 5,4 MB.
- El zip del VPK se escribe a mano en JavaScript (CRC32 + `CompressionStream('deflate-raw')`).
- Trabajos a la vez: `min(3, núcleos/2, deviceMemory/2)`.

**Trampas**
- **Privacidad:** `libvitaGL.a` compilada en el PC lleva dentro la ruta `C:\Users\<nombre>` (información de depuración). Pasar `arm-vita-eabi-strip --strip-debug` a los objetos y bibliotecas antes de empaquetar, y que el empaquetador se niegue si la encuentra (`empaquetar.py`).
- La página no se abre con `file://` (los trabajadores de módulo no cargan): hace falta un servidor local; con Python basta.
- Para probar sin el selector de archivos (el navegador de la app solo sube hasta 10 MB): servir una copia temporal del archivo, llamar a la función `construir` desde la consola y **borrar la copia después**.
- Si las fotos de ventana de Vita3K salen negras, usar capturas hechas por el propio juego.

**Sin probar:** la descarga del compilador desde GitHub que hace el lanzador, otros navegadores que no sean de base Chrome, Linux y PC con poca memoria. No está servida como página en internet: corre en el PC de cada persona.
