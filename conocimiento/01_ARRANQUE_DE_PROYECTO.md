# 01 · Arranque de un proyecto nuevo

## Cómo nació Valdis
1. **Informe de viabilidad antes de escribir código** (11-11): identificar el motor y la versión, medir los datos (texturas, audio, funciones usadas), revisar loaders y recompilaciones existentes, y dar opciones con riesgos.
2. El informe recomendaba **YoYo Loader** (riesgo principal: bytecode 13 sin APK donante). El usuario pidió decompilar y probar, y se eligió un **runner nativo propio**.
3. Primera versión corriendo el mismo día, muy lenta (cargas largas, 1 fps en diálogos). El resto fue medir y optimizar en la consola.

**Lección:** el informe sirve para decidir, no es un contrato. Si la ruta barata depende de una pieza que no controlas (un donante), valora la ruta propia: aquí el juego usaba solo 187 funciones estándar, sin shaders, DLL ni extensiones.

## Qué mirar en la viabilidad
| Pregunta | Por qué decide |
|---|---|
| Motor y versión; ¿bytecode/VM o nativo? | En GameMaker, VM se puede interpretar; YYC (nativo) no |
| Funciones de la API que usa | Es el tamaño real del runner (Valdis: 187 funciones, 51 variables integradas) |
| Shaders, DLL, extensiones, surfaces | Cada una es trabajo y riesgo extra |
| Texturas en RGBA frente a 128 MB de VRAM | Obliga a comprimir (Valdis: ~758 MB sin comprimir) |
| Resolución | 1024×576 → 960×544 escala bien |
| Copia legal y versión exacta | Guardar App ID, build y SHA-256 desde el día 1 |

## Reglas del usuario (aplican a todos los ports)
- Hablar en **español**.
- Solo copias legales; parar si los archivos parecen piratas. Nada del juego en repositorios.
- **Estabilidad y juego 1:1 terminado** antes que extras.
- Objetivo 60 fps; en salas muy exigentes se acepta 30 de dibujo **solo si la lógica sigue a 60 pasos/s**.
- **Para llegar a 60 fps se puede recortar y atajar** (regla del usuario, 8-12-2026): se permiten recortes en sprites, efectos y partículas, y atajos de lógica, para optimizar el juego al máximo. Método y límites: [12, secciones 2 y 4](12_LECCIONES_MOMODORA.md) (no tocar controles, daño, choques ni ritmo).
- **Nunca decir "funciona" si no se vio en la Vita.** Mantener lista de verificado y no verificado. Números honestos.
- Diagnosticar antes de arreglar. Desplegar, capturar y describir.
- Pedir permiso antes de descargar (nombre, origen, tamaño).
- No tocar `ur0:tai/config.txt` sin permiso. Los relojes los sube el usuario, avisando de calor y desgaste.
- **Crear siempre un `docs/ROADMAP.md`** (regla del usuario, 17-12-2026) al empezar el proyecto, enlazado desde el `README`. Debe tener fases desglosadas, el estado de cada tarea con leyenda (✅ visto en la Vita · 🟡 hecho sin verificar · ⬜ sin empezar), las decisiones pendientes y los próximos pasos. Se actualiza en cada build verificada.
- Las herramientas de prueba **no se tiran**: acaban siendo el menú de trucos.
- Memoria: pico < 381 MiB de RAM y < 112 MiB de VRAM, comunicado en cada build.

## Forma de trabajo que funcionó
- **Un `ROADMAP.md` vivo** con estado por tarea, cifras medidas y leyenda de verificación; arriba, un resumen "Qué falta" separado en: lo que puede probar la IA, lo que solo puede el usuario y lo abierto.
- `TESTING.md` con cada herramienta de prueba.
- El usuario juega y reporta en lista (qué pasó, dónde); cada punto recibe número (9.1, 9.2…) y se cierra con evidencia.
- Arnés de PC primero, consola después.
- Documento de **traspaso** para cambiar de PC: reglas, estado, receta de pruebas y roadmap. La memoria de la IA no viaja entre equipos.

## Traspasar un proyecto a otro PC
1. En el PC viejo: documento de traspaso y push a GitHub.
2. Exportar la sesión: pedirle a la IA *"exporta la transcripción de esta sesión (export_transcript con \"self\") y dime la ruta del zip"* (en la versión usada, el menú de la sesión no tenía "Export"). El zip queda en Descargas.
3. En el PC nuevo: extraer el `.jsonl` y generar un compilado legible (solo texto de usuario y asistente). En Valdis, 200 MB de transcripción quedaron en 600 KB.
4. Guardar la transcripción **fuera de git** (`.git/info/exclude`): contiene rutas y datos personales.
5. Lo que **no** viaja por git: `build/`, `decomp/`, arte personal ignorado (`sce_sys_personal/`, `build/arte_oficial/`), `tools/local.env`, emparejamiento del agente.
6. Comprobar que la copia del repo esté al día (`git pull`) antes de compilar: aquí se llegó a compilar una versión vieja.
