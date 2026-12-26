# 29 · Dos VPK: uno para jugar y otro para pruebas

Regla del usuario (25-12-2026), **para todos los ports, nuevos y ya empezados.** Cada compilación para la Vita da dos VPK:

| VPK | Quién lo usa | Qué hace |
|---|---|---|
| **De jugar** | El usuario, para probar a mano | Nada automático: ni recorridos, ni botones simulados, ni saltos de sala, ni comparaciones |
| **De pruebas** | La IA, para todo lo automático | Lo mismo, más las herramientas de prueba |

- Nunca medir en automático con el de jugar, ni darle al usuario el de pruebas.
- Al terminar una prueba automática, **el de jugar** sigue instalado en la consola.
- La release y el zip para otra Vita ([25](25_ZIP_PARA_OTRA_VITA.md)) llevan el de jugar.

## Receta: el mismo programa y una marca ✅ en Vita (Luna Nights)
No hace falta compilar dos veces. Los dos VPK llevan **el mismo `eboot.bin`**; el de pruebas lleva además un archivo `pruebas.txt`. Así lo que se mide es exactamente lo que se juega.

1. Al empezar `main()`, antes de leer ningún archivo de prueba:
   ```cpp
   SceIoStat st; gPruebas = sceIoGetstat("app0:pruebas.txt", &st) >= 0;
   ```
2. Todos los archivos de prueba de `save/` se buscan con **una sola función**, y esa función no encuentra nada si `gPruebas` es falso. Los que se abren por su cuenta (`warp.txt`, `guion.txt`…) también miran `gPruebas`: buscar los `fopen` y `sceIoGetstat` sueltos.
3. Se conservan los trucos que el jugador enciende desde el menú, con su nombre exacto.
4. Una línea en el registro dice cuál es: `[version] VPK de jugar` o `[version] VPK de pruebas`.
5. Nombre distinto bajo el icono: «Juego» y «Juego PRUEBAS».

### ⚠️ Dos `vita_create_vpk` en el mismo CMakeLists
Es una macro y **va sumando** sus opciones de una llamada a la siguiente: el segundo VPK falla con `cannot add ... File already exists`. Hay que vaciarlas antes de cada llamada:

```cmake
set(PACK0 ${VITA_PACK_VPK_FLAGS})
set(SFO0 ${VITA_MKSFOEX_FLAGS})
foreach(v jugar pruebas)
    set(VITA_PACK_VPK_FLAGS ${PACK0})
    set(VITA_MKSFOEX_FLAGS ${SFO0})
    set(resources)
    # ... IDENT, NOMBRE y MARCA segun v ...
    vita_create_vpk(${v}.vpk ${IDENT} eboot.bin VERSION ${VITA_VERSION} NAME ${NOMBRE} FILE ... ${MARCA})
endforeach()
```

## ¿Mismo Title ID o distinto?
- **Distinto (recomendado):** caben los dos a la vez, con dos iconos ([19](19_LECCIONES_TRANSISTORVITA.md)). ✅ en Vita: Luna Nights usa `LUNA00001` para jugar y `LUNA00002` para pruebas, con la misma carpeta de datos. Como comparten partidas, copiarlas antes de cada prueba y restaurarlas después.
- **El mismo:** solo cabe uno en cada Vita e instalar uno sustituye al otro. Hay que volver a poner el de jugar tras cada prueba.

Un Title ID nuevo es una app más en la consola del usuario: preguntarle antes.

## Lista de comprobación
- [ ] Los dos VPK llevan el mismo `eboot.bin` (comparar el CRC dentro del zip), y solo uno lleva la marca.
- [ ] **De jugar:** dejar a propósito un recorrido y botones automáticos en `save/`. Se queda en la pantalla inicial y el registro no tiene ninguna línea de prueba. Quitar después esos archivos.
- [ ] **De pruebas:** un recorrido corto termina.
- [ ] Partidas y ajustes idénticos antes y después.
- [ ] Los scripts solo abren y cierran la app de pruebas, y comprueban que lleva la marca antes de medir.
