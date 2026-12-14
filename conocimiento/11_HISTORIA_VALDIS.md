# 11 · Cronología de Valdis Story PSVITA

Repo público: `Botarguirix/ValdisStoryVita`. Hecho íntegramente con IA (Claude Code); el usuario dirige y prueba.

| Fecha (nov 2026) | Hito |
|---|---|
| 11 | Informe de viabilidad; se elige runner nativo; primera ejecución en la Vita, muy lenta; controles L/R y panel trasero |
| 17–18 | Conversión de datos en la propia consola; volcados y problemas de sprites y fps |
| 19 | vita-agent integrado; roadmap; texturas VDX4; recorrido de 245 salas; límite de enemigos; sewer_11 a 60; Boss Rush de prueba; release v0.5.0-alpha |
| 20 | LiveArea; sesión larga de 74 min sin fugas; arranque 21,6 → 7,6 s; español latino; MODS y TRUCOS; iconos de botones; AOT para usuarios |
| 21 | Boss Rush jugable en el menú |
| 23 | Campaña jugada a mano: cuelgue de audio, tren, rayos, HUD |
| 24 | Rayos corregidos, GFX Low, logros, fuentes, modo Lvl1, AOT en la consola y superinstrucciones; releases v0.9.0 y v0.9.1 |
| 25 | LiveArea del usuario, v0.9.2; **traspaso a otro PC**; segunda Vita; Masterquest y Lvl1 ampliado; etiqueta v0.9.3-alpha |

Estado y pendientes al día: `docs/ROADMAP.md` del repositorio (esta tabla no lo sustituye).

## Cifras para comparar con otro port
245 salas, 6072 scripts, 187 funciones. Recorrido completo (19-11): 211 salas sin frames perdidos, 0,32 % perdidos en total. 28 de 28 jefes en su sala a 60 pasos/s en prueba automática (carga y estabilidad; no combate completo en todas).

## Qué haríamos igual en el próximo
Runner de PC con huellas desde el principio · roadmap vivo con evidencia · herramientas de prueba como futuros trucos · agente en la consola cuanto antes · documentación de traspaso.

## Qué haríamos distinto
Configurar el agente por consola desde el principio · versionar antes de compilar la build que se instala · no tocar cabeceras del AOT sin necesidad · probar en la consola el VPK público antes de preparar una release.
