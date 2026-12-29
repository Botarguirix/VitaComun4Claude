# 26 · Pantalla de carga y pantalla inicial (estándar)

Regla del usuario (25-12-2026), para todos los ports. Primer port que la cumple: Touhou Luna Nights (✅ visto en la
consola: carga con imagen y versión, y menú inicial con volumen e idioma).

## 1. Pantalla de carga con imagen y versión

Al preparar los datos en el primer arranque, y mientras carga en los demás, se ve una pantalla propia, no el cuadro del sistema:

- **Imagen de fondo** de 960×544, elegida por el usuario. Deja despejada la zona del texto: abajo a la izquierda.
  Sustituye al logo de vitaGL y es distinta de `pic0.png`; qué imagen va en cada sitio: [LIVEAREA, sección 7](../guias/LIVEAREA.md) (regla del usuario, 29-12-2026).
- **Qué se está haciendo**, el paso actual, la barra y el porcentaje. En el primer arranque, además: «Solo la primera vez. No cierres la aplicación.»
- **La versión del juego original, siempre visible:** `Steam 1.2.4.6 (build 6049421)`.

### La versión es una variable, no un texto escrito a mano

- Una tabla con las versiones admitidas: número, build, tamaños y SHA-256. Admitir otra versión es añadir una fila.
- La función que da la versión mira los archivos del usuario. Si no están en la tabla, saca el número del propio juego (en Luna
  Nights, el texto `VER x.x.x.x` del ejecutable) para poder decir «la tuya es la 1.2.4.5».
- El mismo valor sirve para la pantalla de carga, la inicial y el mensaje de error.

### Código listo para copiar

`herramientas/vita/pantalla_carga/` (`carga.h`, `carga.cpp`): compone la pantalla en memoria y no depende del motor. Necesita
`stb_image.h` y `stb_truetype.h`. Se sube como una textura a pantalla completa, y en el PC se guarda en un archivo para revisarla.

```cpp
carga::abrir("app0:carga.png", "app0:fuentes/letra.ttf");
carga::Estado e; e.titulo = "Preparando los datos del juego"; e.version = "Steam " + version;
e.paso = "Texturas 17/35"; e.fraccion = 0.46f;
carga::pinta(e, rgba);      // 960x544 RGBA
carga::cerrar();            // antes de cargar el juego: devuelve la memoria
```

- La conversión va en otro hilo; el principal solo vuelve a componer cuando cambia el porcentaje o el paso.
- Repartir la barra según lo que **tarda** cada parte, medido en la consola, y avisar desde todas. Si una no avisa, la barra parece
  colgada (en Luna Nights se quedaba en el 3 % un tercio del tiempo).
- Llamar a `sceKernelPowerTick` en cada vuelta para que la consola no se duerma.
- Borrar la textura antes de iniciar el dibujo del juego.
- **La imagen suele ser arte del juego: puede ir en git y en el VPK público** (reglas del usuario, 25 y 27-12-2026).
  Sin imagen, el código pone un degradado y todo lo demás se ve igual.

## 2. Pantalla inicial: solo lo necesario

Si el juego de PC abre con un menú de configuración, en la Vita solo quedan:

| Opción | En el port |
|---|---|
| Volumen general | ✅ Se elige |
| Idioma | ✅ Se elige |
| Resolución, ventana, pantalla completa | Fija, no se enseña |
| Vsync | Fijo, no se enseña |
| Teclas de PC (F1, F2, «press any key») | Fuera: cruceta y «press any button» |

- Arriba y abajo eligen la fila; izquierda y derecha la cambian; un botón empieza.
- Mantener la letra y los colores del juego.
- No reescribir la lógica si se puede evitar: en Luna Nights el evento original sigue corriendo (guarda la configuración, carga los
  textos) y solo se le esconde la cruceta cuando toca otra fila. El dibujo sí es nuevo.
- Dejar un interruptor para volver a la original (`save/sininicial`).

## Lista de comprobación

- [ ] Primer arranque: imagen, paso, porcentaje y versión, vistos en la consola.
- [ ] Arranque normal: la misma imagen, sin barra.
- [ ] Sin imagen en el VPK: se ve el degradado y el texto.
- [ ] Copia de otra versión: el error dice cuál hace falta y cuál hay.
- [ ] Volumen e idioma se guardan y siguen al reabrir.
- [ ] Todos los idiomas que se pueden elegir se ven bien en los diálogos.
