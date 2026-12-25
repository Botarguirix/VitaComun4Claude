# 25 · En cada release, un zip para jugar en otra Vita

Regla del usuario (25-12-2026), **para todos los ports, nuevos y ya empezados:** cada vez que se publica una release se genera también un zip con **todos los archivos necesarios para jugar en otra Vita**. No hace falta que lo pida: es parte de la release y sin él la release no está terminada.

## Qué lleva
- **El VPK de esa misma release**, con el mismo SHA-256 que el publicado.
- **Todos los datos** que el port lee de la Vita (`ux0:data/<port>/…`): datos convertidos, audio, vídeos y archivos opcionales que se usen, ya colocados en su ruta. Hay que mirar qué abre el port de verdad, no suponerlo.
- **`LEEME.txt`** con lo que hace falta tener instalado, el espacio, los pasos, los controles que no se adivinan y el SHA-256 del VPK.

No lleva partidas, ajustes, registros, volcados, guiones de prueba ni datos de ninguna consola. `libshacccg.suprx` y los plugins no se incluyen: se piden en el `LEEME.txt`.

## ⚠️ Es de uso personal: no se publica
El zip contiene datos del juego. **Se queda en el PC del usuario**: nunca se adjunta a la release, ni se sube a GitHub, ni se comparte. A la release van solo los archivos de siempre ([08](08_EXPORTAR_Y_PUBLICAR.md)). Va en una carpeta que git ignore (`build/zip_vita/`).

## Cómo se hace
[`herramientas/release/zip_otra_vita.py`](../herramientas/release/zip_otra_vita.py) (Python sin dependencias), después de publicar y con el VPK publicado:

```
python -I ../_VitaComun/herramientas/release/zip_otra_vita.py --juego "Dead Estate" --version 0.2.4-alpha ^
  --vpk build/rel024/devita.vpk --datos build/datos=ux0:data/deadestate/datos --datos build/videos=ux0:data/deadestate/videos ^
  --prueba ux0:data/deadestate/datos/game.dat --requisito "libshacccg.suprx en ur0:data/" --nota "Menu MODS: L + R + SELECT."
```

Se niega a escribir donde git no lo ignore, para si falta un archivo de `--prueba`, y relee el zip entero para compararlo con los originales.

## Comprobar antes de darlo por hecho
- [ ] Los datos son los que corresponden a esa versión (si cambió el convertidor, convertir de nuevo).
- [ ] El SHA-256 del VPK del zip es el del publicado.
- [ ] No falta nada: mejor probarlo en una Vita sin el port. Si no se probó, se dice.
- [ ] El usuario tiene la ruta del zip en la respuesta final, y si basta con instalar el VPK encima de la versión anterior.

El zip anterior no se borra sin que el usuario lo diga.
