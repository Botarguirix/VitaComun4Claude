# Lecciones del port de NEO Scavenger (Flash/AS3 → C++ → PS Vita)

Estado a 23-11-2026. Resumen de lo visto hasta ahora en el proyecto `D:\Proyectos\NeoScavengerVita`, pensado para cualquier port futuro de un juego Flash (o de otro motor con lenguaje administrado) a la Vita. Leyenda: ✅ comprobado en la Vita · 🖥️ comprobado solo en PC · ⚠️ estimación sin medir.

---
## 1. Qué se hizo (ruta híbrida)
1. **Extraer** el SWF del ejecutable de Steam (copia legal del usuario) y decompilarlo con JPEXS (`-deobfuscate max`).
2. **Traducir** las 296 clases de AS3 a C++17 con un traductor propio (`as3cpp`), en lugar de reescribir el juego a mano.
3. **Runtime propio** que imita AS3 (`as3rt.h`) y la API de Flash (`flash.h`): listas de visualización, `BitmapData` por software, eventos, texto con las fuentes reales del SWF, carga de archivos.
4. **Arneses**:
   - PC sin ventana: guiones de prueba, capturas, perfilador y medidas de memoria.
   - PC con ventana SDL2: para jugar a mano.
   - Vita: vitaGL, táctil y mando.

## 2. Dónde está hoy
| Hito | Estado |
|---|---|
| 296/296 clases compilan y enlazan, en PC y en la Vita (VPK de 5 MB) | 🖥️ |
| Carga de datos del juego al 100 % (2264 encuentros, 764 tesoros, 105 recetas...) | 🖥️ |
| Menú → creación de personaje → despertar en la instalación → mapa → mover → fin de turno, por guion y sin excepciones | 🖥️ |
| Interfaz a 960×544 con el diseño 800×450 del propio juego y su opción «Stretch» | 🖥️ |
| 4,6 ms por fotograma en PC optimizado (antes 21 ms) | 🖥️ → ⚠️ ~37–55 ms en la Vita |
| Recolector de basura entre fotogramas: 453 → 300 MB al llegar al mapa | 🖥️ |
| Esqueleto vitaGL a 30,0 fps bloqueados (sin el juego) | ✅ |
| El juego traducido corriendo en la Vita | ⬜ pendiente de desplegar |

---
## 3. Pros de la ruta híbrida (traducir y no reescribir)
- **Reglas idénticas al original.** La lógica es la del juego línea a línea. Los fallos que aparecen son del traductor o del runtime, y al corregirlos se arreglan en todo el juego a la vez.
- **Avance rápido una vez que compila.** Cada fallo nuevo suele ser una semántica de AS3 mal imitada, y se arregla en una o dos líneas del runtime.
- **Se puede probar sin la consola.** El arnés de PC con guiones (clic, esperar, captura), un reloj fijo de 33,3 ms y capturas comparables píxel a píxel permite trabajar aunque la Vita no esté disponible.
- **El propio juego resuelve problemas.** NEO Scavenger ya traía un diseño de 800×450 y una opción para estirar la imagen. Con el escenario a 960×544, el juego elige solo su diseño más pequeño, que además ahorra memoria y tiempo de dibujo.
- **Herramientas reutilizables.** El traductor, el runtime, los guiones, el perfilador y el recolector sirven para cualquier otro juego Flash.

## 4. Contras y riesgos encontrados
- **Muchas semánticas sutiles de AS3.** Cada una rompe el juego de forma distinta y a veces sin error visible (lista en la sección 5).
- **Sin recolector de basura, el juego no cabe.** Flash libera solo lo temporal y el C++ traducido no. Hubo que escribir un recolector propio.
- **El dibujo por software es caro.** Flixel pinta cada fotograma en bitmaps a pantalla completa. Sin optimizar, la Vita iría a ~5 fps; tras optimizar, cerca de 30 pero sin garantía.
- **Memoria justa en la Vita.** Unos 300 MB en PC de 64 bits, que con 32 bits deberían ser menos; el límite con DMR es de 381 MiB. Hay que medirlo en la consola.
- **La entrada es de ratón.** Arrastrar, el clic derecho y los pequeños iconos de inventario necesitan un diseño propio para táctil y mando.
- **Dependencia del hardware y del entorno.** Si la Vita está en reposo o el WSL se cuelga, no se puede desplegar ni medir. La regla de no decir que algo funciona sin verlo en la Vita deja mucho trabajo en estado «solo PC».
- **Paridad 1:1 difícil de demostrar.** Algunas diferencias son dudosas sin el original al lado, por ejemplo si al principio se ve o no al enemigo de noche. Hace falta la huella determinista de la fase H.

## 5. Fallos de semántica encontrados (para revisar en el próximo port Flash)
| Síntoma en el juego | Causa real | Solución |
|---|---|---|
| Faltaba la tecla F1 (`Input.justReleased` nulo) | C++ no garantiza el orden de evaluación de los argumentos; GCC los evalúa de derecha a izquierda (`addKey("F"+i, 111+(i++))`) | El traductor evalúa en orden los argumentos con efectos (lambda inmediata) |
| Cierre al ordenar criaturas | `Array.sort` debe dejar los `undefined` al final sin llamar a la función de comparación | `stable_partition` antes de ordenar |
| Cierre al colocar al jugador | `for each` sobre `Array` salta los huecos | `eachValue`/`eachKey` saltan los `undefined` |
| El jugador nunca recibía condiciones y la historia se saltaba | `param1.hasOwnProperty("x")` llamado de forma dinámica devolvía `undefined` | `Object::__call` resuelve `hasOwnProperty` y `toString` |
| No se podía coger ningún objeto | `BitmapData.hitTest` era un stub que devolvía `false` | Implementado contra punto, rectángulo y bitmap |
| Imagen desplazada a 960×544 | `stage.align = ""` significa centrado en Flash | Origen del escenario según `align` en el dibujo y en el ratón |
| Faltaba `stage.loaderInfo.parameters` | El juego lee las FlashVars | Crear un `LoaderInfo` con `parameters` vacío |
| `BIG_ENDIAN` no compila en la Vita | newlib lo define como macro | `#undef` en el runtime |
| Fundidos distintos en cada ejecución | Flixel usa el reloj real (`getTimer`) | Reloj fijo opcional en las pruebas de PC |
| Ya conocidos antes: `-uint`, `toString` oculto, claves de `Dictionary`, identidad de `Function`... | | Ver `docs/ROADMAP_NOTAS.md` del proyecto |

## 6. Rendimiento: qué funcionó
- **Perfilar antes de optimizar.** `gprof` no funciona con MinGW en Windows, así que se escribió un muestreador propio (`sampler.h` + `perfil.py`). Mostró que la lógica del juego apenas cuenta y que el tiempo se iba en operaciones de píxeles del runtime.
- **El Cortex-A9 no divide enteros por hardware.** La mezcla alfa con divisiones por canal era carísima; un camino rápido para destino opaco la evita.
- **Recortar una vez por blit**, no en cada píxel, en `copyPixels` y `fillRect`. Usar `memcpy` y `fill_n` por filas y tablas de columnas para el escalado.
- **Validar cada optimización con capturas idénticas** entre la versión de depuración y la optimizada, y con el reloj fijo.
- **Cuidado con los índices negativos en `std::vector`.** Con `-O2` «funciona», pero con `-O0` las aserciones de libstdc++ (GCC 15/16) abortan. Fue un fallo real que solo apareció en depuración.

## 7. Memoria: el recolector entre fotogramas
- **Marcado y barrido solo entre fotogramas.** En ese momento no hay código del juego en la pila, así que las raíces son conocidas: estáticos (generados), escenario, objetos fijados (clases, `SharedObject`) y lo que pase la aplicación. No hace falta escanear la pila.
- **Condiciones para que sea posible:**
  - el juego no usa funciones anónimas ni anidadas;
  - las funciones guardadas son métodos ligados, cuyo objeto se recorre;
  - los cierres internos del runtime (cargas asíncronas) se evitan recolectando solo con la cola de eventos vacía.
- **Disparo por volumen**: 20.000 objetos o 24 MB de píxeles nuevos, no cada N fotogramas. La pasada cuesta según los objetos vivos (~245.000).
- **Liberar a mano** los bitmaps con dueño único de Flixel al reemplazarlos (`framePixels`, buffers de la cámara). Ahorró 130 MB antes del recolector.

## 8. Entorno y flujo: lecciones prácticas
- En Bash de Windows, los heredocs con Python convierten `\\n` en saltos de línea reales dentro de los literales de C++. Para cambiar código, usar la herramienta de edición de archivos.
- El script de compilación debe **fallar si un objeto no compila**. Antes enlazaba el binario viejo sin avisar y se perdía tiempo.
- Los cambios en las cabeceras del runtime deben forzar la recompilación de todos los objetos.
- WSL puede quedarse colgado en «StopPending». Arreglarlo requiere administrador (`taskkill /F /IM wslservice.exe` y `wsl --shutdown`).
- La Vita en reposo responde al ping pero no abre el FTP (1337) ni el agente (8847). Sin alguien que la encienda y abra VitaShell, no hay despliegue.

## 9. Recomendaciones para el próximo port Flash
1. Montar desde el primer día el arnés de PC con guiones, reloj fijo y capturas comparables.
2. Medir memoria (creada frente a viva) y tiempo por fotograma en PC antes de ir a la consola.
3. Diseñar el recolector pronto: el traductor puede generar `__trace` desde la lista de campos.
4. Buscar en el juego opciones propias de resolución o escalado antes de adaptar la interfaz a mano.
5. Mantener una tabla de fallos de semántica (sección 5) y revisarla al empezar.

## 10. Archivos de referencia en el proyecto NEO Scavenger
- `ROADMAP.md` (fases A–H con estado) y `docs/CONTROLES_VITA.md`.
- `tools/as3cpp/`: traductor, `build_pc.sh` (`OPT=1` optimizado), `run_pc.sh`, `perfil.py`, `direcciones.py`.
- `runtime/`: `as3rt.h` (incluye el recolector `as3::gc`) y `flash.h`.
- `port/pc/`: `main_pc.cpp` (arnés con guiones), `main_sdl.cpp` (ventana), `sampler.h`.
- `port/game/`: `main_game_vita.cpp` y `CMakeLists.txt` (VPK).
- `tests/guiones/`: guiones de prueba.
