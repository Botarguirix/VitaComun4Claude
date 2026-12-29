# 39 · Lecciones de DRAINUS (GameMaker 2.3 o posterior, YYC de 64 bits, matamarcianos)

Motor de Touhou Luna Nights + [traductor de 64 bits](../herramientas/recomp_x64/LEEME.md), sobre vitaGL. 29-12-2026.
✅ medido en la consola (CPU a 333 MHz) · 🖥️ solo en PC o Vita3K · ⚠️ sin confirmar.

## 1. Llegar a 60 fps con lógica traducida
La peor fase pasó de 31 a 42 pasos por segundo a 333 MHz ✅, sin quitar nada del juego.
- **Medir por funciones y luego por líneas.** Un perfilador que muestrea dentro de la función más cara dice qué bucle pesa; sin eso se optimiza a ciegas.
- **Lectura rápida de variables de instancia:** guardar la casilla ya encontrada y comprobar solo que el objeto y su tabla son los mismos.
- **Funciones directas con vuelta atrás:** la función más usada (choques, humo, «está fuera de pantalla») se reescribe a mano solo para el caso corriente. Si algo no es lo esperado, devuelve 0 **sin haber tocado nada** y sigue la versión traducida.
- **Dibujos que solo pintan su imagen:** muchos eventos Draw traducidos no hacen nada más. Detectarlos y dibujarlos desde el motor.
- **Comprobar cada atajo con huellas:** partida grabada con azar fijo y un resumen del estado cada N fotogramas. Si la huella cambia, el atajo está mal. Así se cazó una trampa: un verdadero/falso no es un número y el tipo del resultado también cuenta.
- **`-O2` salió más pequeño y más rápido que `-O1`** en el C traducido ✅. Probar los dos.

## 2. Imágenes que no caben
856 MB de láminas sin comprimir para ~94 MB de sitio.
- Repartir al convertir las láminas de más de 1024 y pasarlas a DXT. Meter un **cuadro blanco en cada hoja**: los rectángulos lisos dejan de cortar los lotes (de ~750 órdenes de dibujo a ~30).
- **Orden aprendido:** cada sala recuerda en qué orden usa sus láminas y pide las siguientes por adelantado. El VPK trae una lista de fábrica y la consola la va completando.
- **Fallo silencioso** ✅: la precarga no soltaba las láminas ya usadas en la misma sala. Al llenarse el sitio dejaba de adelantar sin avisar, y cada imagen nueva paraba el juego ~0,1 s. Solución: soltar las que llevan 15 s sin salir, reintentar lo que no cupo y adelantar 24 (12 no bastan para una animación que gasta una lámina cada 3 fotogramas).
- Al tirar láminas por antigüedad caían primero las ya traídas y **sin estrenar**: dejarlas para el final. Un jefe pasó de parar 0,4 s a nada ✅.
- Al entrar en una fase, esperar a las primeras láminas con la pantalla aún en el cambio (menos de 1 s) en vez de medio segundo a tirones ✅.
- Si una lámina sale mucho antes de lo previsto, moverla en la lista aprendida; si no, falla igual cada vez.
- Preparar **al arrancar** la letra de los avisos: en el primer logro paraba 0,1 s ✅.
- Guardar en disco los efectos ya compilados: la primera vez tardan, las demás no.
- `fread` de 1 KB en 1 KB es muy lento en la tarjeta: leer con `sceIo` en bloques grandes.

## 3. Traductor de 64 bits
- Las tablas de salto de clang van dentro del código: hay que resolverlas antes de traducir.
- Los guiones globales necesitan un hueco para el resultado; sin él, el juego se cierra al arrancar.
- Los `array` se comparten entre variables: copiar al escribir, como el original.
- Un cálculo sin efecto en pantalla puede dar −9,7e-17 en vez de 0: no es un fallo.

## 4. Botones «en bruto»
El juego lee los botones por número (0..15), no por nombre. Hay que contestar en ese orden también. ⚠️ `WonderLabyrinthVita/motor/src/fn_core.cpp` (~589) puede tener el mismo descuido: mirarlo desde su proyecto.

## 5. Menú propio de ajustes
- Si el usuario cambia la letra, **solo diálogos y menús**: los marcadores hechos con imágenes se quedan como son, o salen diminutos.
- Primera opción siempre «Original». Lo que la letra nueva no tenga (japonés, chino) sale con la del juego.
- En Vita3K no están las letras de la consola: hace falta una de reserva o el menú sale vacío 🖥️.
- El marco del menú, dibujado por el motor con los colores del juego. No arrastrar el de otro port.

## 6. Pruebas y consola
- Vita3K carga el código 0x1000 más arriba: restarlo antes de buscar un fallo.
- Saltar a una fase **arrastra el punto de control guardado** y se empieza a mitad, a veces en un tramo vacío: poner a cero el punto de control de la partida de prueba.
- Mirar siempre una captura de lo que se midió: «60 fps» en un tramo sin enemigos no demuestra nada.
- Comprobar que la compilación terminó bien antes de instalar; si falla, el VPK anterior sigue ahí y se mide lo viejo.
- `0x80101112` al instalar = tarjeta llena. Mandar a la papelera no libera sitio: hay que vaciarla con su número de operación.
- `vita_agent livearea layout` se queda colgado; no usarlo.
- El motor no toca los relojes. Anotar siempre con cuáles se midió.
