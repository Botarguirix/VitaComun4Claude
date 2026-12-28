# 24 · Qué convierte la Vita y qué se hace en el PC

Pedido del usuario (25-12-2026): **todo port debe traer la herramienta para que cada persona genere su versión, incluida la
rápida, desde sus propios archivos originales.** O la conversión va dentro del VPK (Valdis, ShotgunK, DDVita) o hay un convertidor
de PC. Que solo exista en la máquina del autor no vale. El convertidor de PC está explicado en [16](16_CONVERTIDOR_EN_PC.md).

Leyenda: ✅ visto en la consola · 🖥️ solo en PC · 📄 lo dice la documentación de ese port, no comprobado aquí · ⚠️ sin confirmar.

## La regla

1. **Los datos se convierten en la Vita**, con el mismo código C++ que en el PC, en el primer arranque.
2. **La lógica se lee o se traduce en la Vita si el juego la trae como datos** (bytecode, Lua, tablas).
3. **Al PC solo va lo que la Vita no puede hacer:** traducir lógica que ya viene compilada a código máquina, y lo que necesite un
   compilador (gcc de VitaSDK).
4. El VPK que se comparte no lleva datos ni lógica traducida del juego. El arte del icono y la LiveArea sí puede ir (regla del usuario, 27-12-2026).

## Tabla para decidir

| Trabajo | ¿Dónde? | Notas |
|---|---|---|
| Leer `data.win`, `.sgr`, archivos de Unity, PAK, ZIP | **Vita** | Leer por trozos, no el archivo entero en memoria |
| Sacar datos de un instalador `.exe` (CAB/LZX) | **Vita** | `herramientas/convertidor/cab_lzx/` |
| PNG → texturas DXT | **Vita** | Lo más lento; una textura cada vez y con barra de progreso |
| Sacar el audio | **Vita** | Mejor extraer sin recomprimir |
| Salas, caminos, fuentes, tablas del juego | **Vita** | |
| Bytecode de GameMaker (VM) | **Vita** | Intérprete, o traducción en la consola (`vaot` de Valdis) |
| Lua | **Vita** | Se ejecuta tal cual |
| C# (.NET) | Depende | Los datos, en la Vita. Las reglas del juego hay que reescribirlas a mano en el motor (DDVita) |
| Lógica ya compilada: GameMaker **YYC**, C++, IL2CPP | **PC** | Traducirla a C y compilarla. Buscar antes otra edición del juego que traiga bytecode |
| Versión rápida con AOT de PC (C++ generado + gcc) | **PC** | Es una mejora; la versión compartible debe funcionar sin ella |
| Icono y LiveArea con arte del juego | **PC** | Van dentro del VPK, también del público (regla del usuario, 27-12-2026) |
| Shaders | **Vita** | Los compila `libshacccg.suprx`, que pone el usuario |

## Cómo saber cuál es tu caso (al empezar el proyecto)

- **GameMaker:** si `data.win` trae la sección `CODE` con contenido, hay bytecode → todo en la Vita. Si falta o está vacía, es
  YYC → la lógica necesita PC. Mirar también las ediciones de Mac, Linux y consola: a Momodora la salvó el `game.ios` de Mac para
  los **datos**, aunque su lógica también es YYC.
- **Unity:** `Managed/Assembly-CSharp.dll` = Mono (se puede leer). `GameAssembly.dll` = IL2CPP (compilado).
- **Lua, Python, JavaScript, AS3:** guiones que se leen; mirar si el intérprete cabe y llega a los fps.

Escribirlo en el informe de viabilidad y en el roadmap: qué convierte la Vita, qué necesita PC y qué se podrá compartir.

## Lo que ya hacen los ports

| Port | Datos | Lógica | ¿Se puede compartir el VPK? |
|---|---|---|---|
| Valdis Story | 📄 En la Vita, desde `data.win` | 📄 Bytecode: intérprete y traducción en la consola. Además, `CONVERTIR.bat` para la versión rápida | Sí, el normal. El rápido, no |
| Shotgun King | 📄 En la Vita, desde `data.sgr` | 📄 Lua | Sí |
| DDVita (Unity) | 📄 En la Vita, desde `_Data/` y `UnityPlayer.dll` | 📄 Reescrita a mano en C++ | Sí |
| FTLVita, Aquatic | ✅ En la Vita (tiempos en [16](16_CONVERTIDOR_EN_PC.md)) | Ver su documentación | Ver 16 |
| Momodora (YYC) | ✅ En la Vita, desde `game.ios`, hasta el título | PC: convertidor | No, el que lleva la lógica |
| **Touhou Luna Nights (YYC)** | ✅ En la Vita, desde `data.win` (abajo) | PC: convertidor | No, mientras la lógica vaya dentro |

## Ejemplo medido: Touhou Luna Nights (25-12-2026)

- **Datos:** `data.win` de 52 MB → 40 MB convertidos. En el PC, 4,8 s y **40 MB de memoria como máximo**; salida idéntica a la que
  se usa en la consola. ✅ En la Vita, a 500 MHz: **unos 80 s**
  (12 de comprobar los SHA-256), con los 241 archivos idénticos a los del PC, también al cortarla a la mitad y reanudarla.
- **Tampones grandes:** newlib lee y escribe de 1 KB en 1 KB. Con `setvbuf` de 64 a 256 KB, justo después de cada `fopen`, la misma
  conversión bajó de 125 a unos 80 s sin tocar nada más.
- **Lógica:** 2.328 funciones traducidas de x86 a C que ocupan **44 MB** ya compiladas para la Vita. Traducirlas en el PC tarda
  menos de un minuto; compilarlas, unos 50. La consola no tiene compilador, así que esta parte sigue en el PC.

Lección: antes de decir «eso va en el PC», mirar si el conversor ya es C++ sin dependencias y **medir su pico de memoria**.

## Receta: conversión dentro del VPK

1. El conversor es C++ sin Python ni programas externos, y el mismo archivo se compila para PC y para Vita.
2. Al arrancar: si faltan los datos, buscar los originales en `ux0:data/<juego>/game/`. Si no están, decir **qué** copiar y **dónde**.
3. Comprobar que es la versión admitida (tamaño y hash) antes de empezar.
4. Comprobar el espacio libre: copia original + datos convertidos.
5. Marca `convirtiendo` al empezar, y se borra al terminar. Si aparece al arrancar, la conversión se cortó: se repite.
6. Escribir cada archivo con otro nombre y renombrarlo al acabar.
7. Pantalla de carga con imagen, avance y versión ([26](26_PANTALLA_DE_CARGA_E_INICIAL.md)), y consola sin suspender (`sceKernelPowerTick`).
8. Guardar la versión del formato, para rehacer solo lo que cambie en una actualización.
9. No tocar nunca `save/`.
10. Comparar byte a byte lo hecho en la Vita con lo del PC.

## Receta: lo que se queda en el PC

- Un doble clic (`CONVERTIR.bat`), como en [16](16_CONVERTIDOR_EN_PC.md). Que solo haga la lógica, si los datos los convierte la Vita.
- **La versión rápida también tiene que salir de ahí.** Si el autor usa atajos que no se publican, decir cuáles y cuánto se pierde.
- Probarlo en un clon limpio en cada versión, y comparar con lo que se probó en la consola.
- Si cambia el traductor, avisar en las notas de que hay que borrar la traducción anterior: el convertidor la reutiliza.

## Ideas sin probar (⚠️)

- **Separar la lógica en un módulo aparte** (`.suprx`): el VPK llevaría solo el motor y se podría compartir, y el PC generaría
  únicamente ese módulo. Falta comprobar que cargue con 44 MB de código y que no pierda velocidad.
- **Traducir x86 a ARM en la propia Vita**, función a función al usarse. Existe la base para memoria ejecutable
  (`sceKernelAllocMemBlockForVM`, en `vaot.cpp` de Valdis), pero no se ha medido cuánta concede el sistema, y el resultado sería
  más lento que lo que optimiza gcc. No prometerlo sin un prototipo.

## Lista antes de publicar

- [ ] El README dice qué copiar, dónde, qué versión del juego y si hace falta PC.
- [ ] `unzip -l` del VPK: nada del juego. Si `eboot.bin` lleva lógica traducida, no se adjunta.
- [ ] Una persona sin nuestra carpeta `work/` puede llegar a la versión rápida.
- [ ] Primer arranque probado en la Vita con la carpeta de datos vacía (sin borrar las partidas).
