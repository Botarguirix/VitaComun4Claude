# 03 · Decompilación, análisis y datos del juego

> `decomp/` y todo lo extraído es material con copyright: solo local, siempre en `.gitignore`. En los documentos se citan nombres de scripts o variables, nunca su código.

## GameMaker (UndertaleModTool)
Herramienta: UndertaleModTool **CLI 0.9.2.0** en `tools/utmt_cli/`.
```bash
tools/utmt_cli/UndertaleModCli.exe dump "<steam>/data.win" -o decomp -c UMT_DUMP_ALL
```
Valdis: salen 6072 archivos GML en `decomp/CodeEntries/` en pocos minutos. Nombres: `gml_Object_<obj>_<Evento>_<n>`, `gml_Script_<nombre>`, `gml_RoomCC_<sala>_<id>_Create` (código por instancia colocada).

## Juegos nativos (C/C++): Ghidra siempre disponible
Regla del usuario: **siempre se pueden usar herramientas como Ghidra** sobre el ejecutable de la copia legal del usuario. Úsalas antes de inventar
o adivinar valores. Lo que sale de ellas (pseudocódigo, ensamblador, valores) se queda en `work/` y no se sube.
- **Ghidra en modo sin ventana** (`support/analyzeHeadless`): `-process <exe> -noanalysis -readOnly -scriptPath <tools/ghidra>
  -postScript <Script>.java <salida> <Clase::función...>`. Un proyecto ya analizado se reutiliza en cada consulta (segundos, no minutos).
- **Si el juego trae PDB** (Vagante), da los nombres de clases, campos, enumeraciones y funciones. El pseudocódigo de Ghidra pierde
  desplazamientos (`this->_padding_`); el **ensamblador anotado con el PDB** los recupera. VaganteVita tiene un lector propio de PDB
  (`tools/pdb/pdb_types.py`: estructuras, `--buscar`, `--enum`) y un anotador (`tools/pdb/anotar_asm.py`).
- **Constantes en coma flotante**: el código las lee de direcciones (`MOVSS XMM0,[0x00b1ffdc]`): leerlas del propio `.exe`
  (cabecera PE → sección → desplazamiento).
- **Leer las ramas a mano**: un anotador lineal mezcla los valores de todas las ramas. Para fijar una cifra, seguir los saltos en el
  ensamblador (ejemplo en Vagante: aceleración 0,6 en suelo, 0,2 al girar, 0,25 en el aire; rozamiento ×0,8 y ×0,9).
- **Mensajes de registro del propio juego** (p. ej. `generateFloor SEED=`) señalan dónde está cada sistema.

## Inspeccionar sin decompilar
Merece la pena escribir un volcador propio del formato (en Valdis, `vsdinfo game.vsd`): `objects`, `rooms`, `roominst SALA`, `roompos SALA`, `findobj A B C` (en qué salas está cada objeto y con qué sprite), `strings`, `vars`, `funcs`, `events`, `collisions`, `code NOMBRE`, `spritepages`, `sounds`, `bg N`, `roombgs SALA`.

## Cómo encontrar una mecánica (método)
1. Buscar el **texto visible** (nombre del objeto, mensaje) → da el índice interno. Ej.: "Masters Scroll" → objeto 64.
2. Buscar cómo se usa ese índice → variables (`global.item_64`) y **quién suma con ellas** (`global.sheath_max = item_64 + …`).
3. Mirar el **bloque de trucos del propio juego** (en Valdis, en `general_control_Create`): enseña los valores válidos (armaduras a nivel 3, banderas de desbloqueo).
4. Mirar guardar/cargar (`save_*_script`, `load_*_script`) para saber qué persiste.
5. Si cambias una variable, recalcular las derivadas.

## Hallazgos de GMS1 que afectan a un port
- **Sin cortocircuito:** `a && b` evalúa siempre las dos partes. Produce lecturas de instancias `noone` que **no** son fallos del runner.
- Rutas de Windows (`data_1\x.png`) en `sprite_add` / `background_add`: normalizarlas.
- Referencias muertas a carpetas que no existen (`data_3/`, `data_4/`): el juego usa los sprites incrustados.
- El código de creación de sala se ejecuta sobre una instancia "dummy" (id 0); sin ella se pierden variables.
- Muchos objetos reciben variables en el **código de creación de cada instancia** colocada (`patrol_range`, destinos de teletransporte). Una instancia creada por código no las tiene.
- No siempre hay un objeto padre común para "enemigos": hay que hacer la lista explícita.

### Semántica del motor de YoYo 1.4 (sacada del ejecutable de Mac con símbolos y comprobada frame a frame contra el original, Momodora 01-12-2026)
- En `CInstance`, `x`, `y`, `xprevious`, `yprevious`, `xstart`, `ystart`, `hspeed`, `vspeed`, `speed`, `direction`, `image_index`, `image_speed`,
  las escalas, `image_angle`, `image_alpha` y `depth` son **float**. Con double, `image_index += 0.2` llega justo al entero y el fin de animación salta un frame antes.
- Orden del paso (`DoAStep`): `xprevious = x` → animación → Begin Step → timelines → alarmas → teclado → ratón → Step → movimiento →
  Other → colisiones → End Step → partículas → dibujo.
- **Cambio de sala a mitad de paso:** tras cada fase, si hay sala pendiente, se corta el paso y ese frame no se dibuja. Mientras está pendiente,
  las instancias no persistentes no ejecutan ningún evento y las persistentes solo Create, Destroy, Alarm y Other (`Perform_Event_Object`).
  Por eso, si la creación de `rmInit` llama a `room_goto_next`, no se gasta ningún paso en `rmInit`.
- Alarmas: entero (`lrint` del valor en float; índice > 11 → 0); si es ≥ 0 se resta 1 y, si queda en 0, se dispara. Se recorren por número de
  alarma y por objetos que tengan ese evento.
- Ids: instancias nuevas desde `GEN8.LastObj` + 1; instancias de sonido desde 400000.
- Cada evento se reparte **por objeto** (los objetos con ese evento y, dentro, sus instancias), no por instancia.

## Conversión de datos
Formato propio (en Valdis `game.vsd` + `tex/*.vdx` + `snd/*.wav`), generado **desde la copia del usuario**, en la propia Vita en el primer arranque (pico ~49 MB de RAM) o en PC (`tools/build_vsdata.py`, `vsconv`).
- Texturas: DXT1/DXT5 + LZ4 (VDX4): 94 → 53 MB.
- Tiras de más de 4096 px: partirlas por fotogramas enteros.
- La conversión debe poder **reanudarse** si se interrumpe.
- Comprobar la huella del archivo original y avisar si es otra build.
