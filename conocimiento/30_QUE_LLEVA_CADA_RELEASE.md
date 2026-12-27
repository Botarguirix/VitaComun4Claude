# 30 · Qué lleva cada release en GitHub

Regla del usuario (27-12-2026), **para todos los ports:** cada release trae las herramientas para usar los archivos originales de cada persona, y en GitHub no hay nada más del juego: solo esas herramientas, o el VPK que las incluya.

Completa [16](16_CONVERTIDOR_EN_PC.md) (cómo se hace el convertidor) y [24](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md) (qué va en la Vita y qué en el PC). Lo nuevo es que **la herramienta se adjunta en cada release**, no basta con que esté en el repositorio.

## Qué se adjunta
| El VPK… | Se adjunta |
|---|---|
| Convierte los originales en la Vita y no lleva nada del juego | El VPK |
| No lleva nada del juego, pero los datos se preparan en el PC | El VPK y el convertidor |
| Lleva lógica traducida, datos o código derivado del juego | **Solo el convertidor.** El VPK lo genera cada persona en su PC y no se comparte |

## Qué no sube nunca
Datos, sonido, textos, código del juego o traducido de él, VPK personales, partidas, registros, direcciones de consolas, correos y claves. Vale para el repositorio, su historial, las etiquetas y los adjuntos.
Las imágenes del port siguen la regla del 25-12-2026 ([20](20_REGLAS_BASICAS.md)). El zip para otra Vita ([25](25_ZIP_PARA_OTRA_VITA.md)) se queda en el PC.

## Antes de publicar
- [ ] El paquete lo hace un programa que solo mete una lista cerrada de carpetas y tipos de archivo, y se niega si ve algo privado.
- [ ] Se abre el paquete en una carpeta vacía, se convierte desde ahí y sale el VPK sin errores.
- [ ] Se comprueba la versión del juego por SHA-256, con un mensaje claro si no es la admitida.
- [ ] Se descarga lo publicado y su SHA-256 coincide con el probado.
- [ ] Las notas dicen qué hace falta, qué versión del juego vale y qué no se ha probado en la Vita.

## Ejemplo
[ShogunShowdownVita](https://github.com/Botarguirix/ShogunShowdownVita): el VPK lleva lógica traducida, así que la release solo trae el convertidor (`CONVERTIR.bat`). El paquete lo hace `tools/haz_publico.py`.
