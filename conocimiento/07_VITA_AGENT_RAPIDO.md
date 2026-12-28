# 07 · vita-agent: conectar y trabajar rápido

> **¿Sin instalar o con dudas de cómo usarlo?** Guía completa paso a paso: [../guias/VITA_AGENT.md](../guias/VITA_AGENT.md).

Cliente: vita-agent-use (commit `ae140b9`) en **WSL/Ubuntu** (usa `fcntl`: no va en Windows nativo). Plugins en la consola: `vita_agent_kernel.skprx`, `vita_agent_loader.suprx`, `vita_agent_shell.suprx` (ver [../ENTORNO.md](../ENTORNO.md)). Consolas y direcciones de este PC: (archivo local, no publicado).

## Antes de nada: ¿ya está montado?
```powershell
wsl.exe -d Ubuntu -e bash -c 'ls -d ~/vita-agent-use ~/va-venv ~/vita-agent-config* ~/wsl-agent*.sh; pgrep -af vita_agent.py || echo sin-clientes'
```
El aviso `Failed to start the systemd user session` no impide nada.

## ⚠️ Con varias Vitas: una configuración por consola
Cada configuración apunta a **una** IP (`config.json`). Para otra consola **no se reescribe**: se crea otra carpeta y otro lanzador.
```bash
# ~/wsl-agent-<proyecto>.sh
export VITA_AGENT_CONFIG_DIR="$HOME/vita-agent-config-<proyecto>"
cd ~/vita-agent-use && exec ~/va-venv/bin/python client/vita_agent.py "$@"
```
En el proyecto, `tools/local.env` (ignorado por git): `VITA_AGENT_SCRIPT=/home/<usuario>/wsl-agent-<proyecto>.sh`.
**Antes de instalar o lanzar, confirmar con `system snapshot` que `ip_address` es la consola objetivo** y mirar `foreground` (puede estar abierta la app de otro proyecto o el usuario jugando). Ocultar IMEI y MAC al mostrar la salida.

## Emparejar una consola nueva (5 minutos)
| Paso | Quién | Puerto |
|---|---|---|
| 1. VitaShell → SELECT (FTP) | Usuario | 1337 |
| 2. `python bootstrap_noninteractive.py <ip> ~/vita-agent-config-<proyecto> Claude` (solo lee `config.txt`) | IA | 1337 |
| 3. Cerrar VitaShell, consola despierta | Usuario | — |
| 4. `session pair` → comparar la huella y pulsar **OK** | IA + usuario | 8847 (órdenes: 8848) |
| 5. `system snapshot` y `screen capture` | IA | 8848 |

Si falla con *"Remote end closed connection"*: la consola no aceptó (no vio el aviso o VitaShell seguía abierto). Comprobar el 8847 y reintentar avisando al usuario **antes** de lanzar. Si falta `pc/credentials.json`, no quedó emparejada. El 1337 **no** sirve para emparejar.

## Órdenes del día a día (`tools/va.sh …`)
`system snapshot` · `app launch|close|running TITLEID` · `screen capture --output /mnt/d/.../x.jpg` · `input submit /mnt/d/.../tap_X.json` · `fs list|upload --yes|download|move --yes`.

**Usar siempre rutas absolutas `/mnt/...`**: el lanzador hace `cd` a la carpeta del agente y las relativas fallan con `client_error / No such file`. En Git Bash, anteponer `MSYS_NO_PATHCONV=1` cuando un argumento empiece por `/mnt/`.

## Ciclo rápido
1. Compilar y verificar el VPK.
2. `system snapshot`: IP correcta y nadie usando la consola.
3. **Copiar las partidas al PC** (todo menos el log, incluidas subcarpetas).
4. `VPK=<ruta> tools/deploy.sh --no-launch`.
5. Verificar que el tamaño de `eboot.bin` en `ux0:app/<TITLEID>` coincide con el del VPK.
6. Lanzar y manejar con [../herramientas/vita/vita_pasos.sh](../herramientas/vita/vita_pasos.sh): pulsaciones, esperas y capturas en una orden.
7. Cerrar la app, **mover** el log a `pruebas/log_<hora>.log` y descargar esa copia.
8. Retirar archivos de prueba (`fs move` a `pruebas/`).

Tiempos orientativos (Valdis): ~35–40 s desde lanzar hasta la intro. Cada orden del agente tarda unos segundos.

## Manejar menús sin romper nada
- **Capturar antes de cada paso importante**: el cursor inicial cambia (a veces está en "Reintentar" y una pulsación carga partida).
- Intros: pulsación mantenida; algunas escenas piden mantener ~3 s (JSON propio: `{"duration_us":3500000,"events":[{"at_us":0,"buttons":["CROSS"]},{"at_us":3300000,"buttons":[]}]}`).
- Al crear partida, **elegir una ranura vacía** y comprobarlo en la captura.
- **Si la pantalla cambia sin que hayas enviado nada, el usuario está jugando:** parar las entradas, no cerrar el juego, retirar solo tus archivos y decírselo. Avisar si `godmode` pudo quedar cargado.

## Reglas de seguridad
- Un solo cliente a la vez.
- PS + SELECT detiene el agente. Emparejamientos y permisos los aprueba el usuario.
- **Nunca `fs trash` sobre una ruta que se vaya a reutilizar** (actúa tarde y borra el archivo nuevo: se perdieron partidas dos veces). `fs move` no sobrescribe. `fs download` puede devolver una copia vieja: verificar con `fs list`.
- No leer el log con el juego abierto (bloquea su escritura).
- No regenerar ni borrar configuraciones de emparejamiento existentes.
- Con la pantalla apagada el juego se congela (vitaGL espera a la pantalla). Con botones simulados dentro del motor la consola la apaga sola: mandar `screen on` cada 6 s mientras se mide ([31](31_LECCIONES_RINGO_ISHIKAWA.md)).
- El agente no puede suspender la consola ni pulsar el botón PS.

- **Subir a una ruta existente un archivo del mismo tamaño puede dejar el contenido anterior** (VaganteVita, 17-12: un `config.ini`
  con `dxt = 1` llegó como `dxt = 0`). Para pruebas, subir archivos con nombre nuevo (`modo-<etiqueta>.cfg`) en vez de reescribir
  uno fijo, y comprobar lo que leyó el juego en su registro.

## Permisos de archivos (ACL) · ESA, 17-12-2026 ✅
- Un `fs upload` grande a `ux0:data/<carpeta>` puede subir todos los bytes y fallar al verificar con *"Denied by file policy … code -4"* (un `.exe` de 8 MB pasó; el `Assets.dat` de 42 MB, no).
- Arreglo: `acl request --timeout 120 ux0:data/<carpeta>` → el usuario pulsa OK en la consola → `"state":"approved","persistent":true`. Vale para toda la carpeta y queda guardado.
- Si responde `busy` justo después del fallo, esperar ~15 s (la consola sigue con la verificación) y repetir.
- Pedirlo al crear el proyecto, junto al emparejamiento, para no cortar la primera subida de datos.
- El emparejamiento puede fallar varias veces con *"Remote end closed connection"* aunque el 8847 esté abierto; en ESA entró al reintentar con la consola en la pantalla de inicio y VitaShell cerrado.
