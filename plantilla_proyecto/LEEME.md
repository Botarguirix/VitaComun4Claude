# Plantilla de proyecto

Esqueleto común para cada port. No se usa a mano: `herramientas/nuevo_proyecto.sh` la copia y rellena los huecos `@@…@@`.

| Archivo | Para qué |
|---|---|
| `CLAUDE.md` | Lo primero que lee Claude: reglas, consola, dónde está todo |
| `docs/ROADMAP.md` | Estado vivo, cifras medidas, lista ✅/🖥️/⬜ y "Qué falta" |
| `docs/VIABILIDAD.md` | Informe antes de escribir código (motor, cifras, camino, riesgos) |
| `docs/SALAS.md` | Una fila por sala/nivel con estado ✅/⚠️/❌/⬜, carga, fps y notas (`herramientas/salas/salas_md.py`) |
| `docs/TESTING.md` | Herramientas de prueba y cómo se verifica |
| `tools/local.env.example` | Copiar a `tools/local.env` (ignorado): lanzador del agente, consola, rutas |
| `tools/va.sh` | Atajo al agente de la Vita desde Git Bash |
| `tools/deploy.sh` | Subir, instalar, lanzar y capturar (nombre único por subida) |
| `tools/vita_input/` | Pulsaciones para `herramientas/vita/vita_pasos.sh` |
| `.gitignore`, `.gitattributes` | Nada del juego ni de builds en git; LF |
| `work/` | Datos derivados del juego (ignorado). Lo pesado puede vivir en WSL (`~/<proyecto>`) |
