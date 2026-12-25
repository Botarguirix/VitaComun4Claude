# 24 · Lecciones de Vagante (motor propio en C++ sobre los datos del juego)

Proyecto: VaganteVita. Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ sin confirmar. Fecha: 25-12-2026.

## Menús: copiar los del original, no diseñar otros ✅
Regla derivada de una queja del usuario («no se parece en nada ni se siente igual»).
- Antes de dibujar un menú, capturarlo en el original y abrir los gráficos de interfaz del juego (paneles, pestañas, iconos, botones). Casi siempre están todos.
- Averiguar la **resolución lógica del original** (aquí 640×360) y componer el menú con una `View` de ese tamaño: las posiciones salen de la captura sin convertir. Escalar el texto para que caiga en píxeles enteros (640→960 es ×1,5: texto a ×4/3).
- Respetar **dónde** vive cada menú: un panel pequeño en una esquina con el juego visible se siente muy distinto de una ventana centrada, aunque tenga los mismos datos.
- El orden de los iconos suele ser el del `enum` del juego (aquí, icono = tipo + 1): leerlo del ejecutable en vez de adivinar mirando.
- Anotar lo que sea propio (pestañas sin captura, colocación).

## Probar menús con el mando, no con el piloto ✅
- El piloto automático se salta el título y no pulsa botones de interfaz. Para menús: modo manual con pulsaciones (`input submit` + captura) y un archivo de prueba que abra cada pestaña sola.
- Antes de pulsar CRUZ en un título, mirar qué entrada sale elegida (puede ser «Continue» si quedó una partida guardada).

## Recursos ✅
- Todo gráfico nuevo tiene que entrar en la **lista de precarga**: si falta, se dibuja un cuadrado blanco sin ningún error (aquí pasó varias builds sin verse).

## Pruebas
- Un archivo de control que regale el objeto y deje la vida en 1 prueba en un minuto una resurrección que jugando tardaría mucho. ✅
- Si el piloto no puede rematar a un jefe, forzar la victoria tras N segundos **solo en la prueba** para ver lo que viene después, y decirlo al informar. ✅

## PC de pruebas ⚠️
- Con el control del PC, un juego OpenGL puede salir en blanco en la captura de ventana y la pantalla completa devolver 0×0 (causa sin confirmar; el PC no estaba bloqueado). No insistir: usar capturas guardadas y los gráficos del juego. Guardar capturas de **todos** los menús del original la primera vez que se pueda.

## Sin lo que no se puede sacar del original
- Lo que se invente (cifras, botones, dibujos) se marca como propio en el código y en «Cambios respecto al original» del ROADMAP.
