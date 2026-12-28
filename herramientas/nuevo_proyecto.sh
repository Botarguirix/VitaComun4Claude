#!/usr/bin/env bash
# Crea un port nuevo desde plantilla_proyecto/ junto a _VitaComun (en la carpeta de proyectos).
#   bash herramientas/nuevo_proyecto.sh <CarpetaVita> "<Juego>" <consola> [opciones]
#   opciones: --titleid ABCD00001  --appid 123456  --buildid 789  --tienda Steam  --motor "GameMaker 1.4"
#             --sin-agente (no crea la configuración del agente en WSL)  --sin-reserva
# Qué hace: copia la plantilla, rellena los huecos, crea tools/local.env, git init (sin commit, correo noreply),
# crea en WSL ~/vita-agent-config-<proy><consola> y ~/wsl-agent-<proy><consola>.sh (sin emparejar) y reserva la consola.
# Lo que queda para el usuario: aceptar el emparejamiento en la Vita (session pair) y pegar PROMPT_INICIO.md.
set -euo pipefail
VC="$(cd "$(dirname "$0")/.." && pwd)"
RAIZ="$(dirname "$VC")"
[ $# -ge 3 ] || { sed -n 2,8p "$0"; exit 2; }
CARP="$1"; JUEGO="$2"; CONS="$3"; shift 3
TITLEID="XXXX00001"; APPID="?"; BUILDID="?"; TIENDA="Steam"; MOTOR="?"; AGENTE=1; RESERVA=1
while [ $# -gt 0 ]; do
  case "$1" in
    --titleid) TITLEID="$2"; shift 2 ;;  --appid) APPID="$2"; shift 2 ;;
    --buildid) BUILDID="$2"; shift 2 ;;  --tienda) TIENDA="$2"; shift 2 ;;
    --motor) MOTOR="$2"; shift 2 ;;      --sin-agente) AGENTE=0; shift ;;
    --sin-reserva) RESERVA=0; shift ;;   *) echo "opción desconocida: $1"; exit 2 ;;
  esac
done
case "$TITLEID" in [A-Z][A-Z][A-Z][A-Z][0-9][0-9][0-9][0-9][0-9]) ;; *) echo "Title ID inválido: $TITLEID (4 letras + 5 cifras)"; exit 2 ;; esac
DST="$RAIZ/$CARP"
[ -e "$DST" ] && { echo "ya existe $DST: no toco nada"; exit 1; }
PROY="$(echo "${CARP%Vita}" | tr 'A-Z' 'a-z' | tr -cd 'a-z0-9')"     # nombre corto: "SeaSaltVita" -> "seasalt"

cp -r "$VC/plantilla_proyecto" "$DST"
rm -f "$DST/LEEME.md"
mkdir -p "$DST/work" "$DST/build"
esc() { printf '%s' "$1" | sed 's/[&|\\]/\\&/g'; }
find "$DST" -type f \( -name '*.md' -o -name '*.sh' -o -name '*.example' \) -print0 | while IFS= read -r -d '' f; do
  sed -i -e "s|@@JUEGO@@|$(esc "$JUEGO")|g" -e "s|@@TIENDA@@|$(esc "$TIENDA")|g" -e "s|@@APPID@@|$APPID|g" \
         -e "s|@@BUILDID@@|$BUILDID|g" -e "s|@@MOTOR@@|$(esc "$MOTOR")|g" -e "s|@@TITLEID@@|$TITLEID|g" \
         -e "s|@@CARPETA@@|$PROY|g" -e "s|@@PROY@@|$PROY$CONS|g" -e "s|@@CONSOLA@@|$CONS|g" "$f"
done
chmod +x "$DST"/tools/*.sh

# tools/local.env real (ignorado por git)
WSLUSER="$(wsl.exe -d Ubuntu -e whoami 2>/dev/null | tr -d '\r\0' || true)"
sed "s|<usuario_wsl>|${WSLUSER:-<usuario_wsl>}|" "$DST/tools/local.env.example" > "$DST/tools/local.env"

( cd "$DST" && git init -q && git config user.email "332337963+Botarguirix@users.noreply.github.com" && git config user.name "Botarguirix" )

if [ "$AGENTE" = 1 ]; then
  IP_BASE="$(sed -n 's/^IP_BASE=//p' "$VC/(archivo local, no publicado)" 2>/dev/null | head -1)"
  IP_BASE="${IP_BASE:-192.168.1}"
  wsl.exe -d Ubuntu -e bash -c "
    set -e; C=\$HOME/vita-agent-config-$PROY$CONS; L=\$HOME/wsl-agent-$PROY$CONS.sh
    if [ -e \"\$C\" ]; then echo \"ya existe \$C: no lo toco\"; else
      mkdir -p \"\$C\"
      printf '{\n  \"device_dir\": \".\",\n  \"vita_ip\": \"%s\",\n  \"agent_name\": \"Claude\",\n  \"screen_off_when_done\": false\n}\n' '$IP_BASE.$CONS' > \"\$C/config.json\"
      printf '#!/usr/bin/env bash\nexport VITA_AGENT_CONFIG_DIR=\"%s\"\ncd ~/vita-agent-use && exec ~/va-venv/bin/python client/vita_agent.py \"\$@\"\n' \"\$C\" > \"\$L\"
      chmod +x \"\$L\"; echo \"agente: \$L (falta emparejar: \$L session pair)\"
    fi" | tr -d '\0'
fi

if [ "$RESERVA" = 1 ]; then
  bash "$VC/herramientas/vita/vita_reserva.sh" tomar "$CONS" "$CARP" "creado con nuevo_proyecto.sh" || echo "aviso: no se pudo reservar la .$CONS"
fi

cat <<EOF

Proyecto creado: $DST
Siguiente:
  1. Encender la Vita .$CONS con VitaShell cerrado y emparejar: wsl.exe -d Ubuntu -e ~/wsl-agent-$PROY$CONS.sh session pair  (el usuario pulsa OK)
     y pedir permiso de escritura para los datos: ~/wsl-agent-$PROY$CONS.sh acl request --timeout 120 ux0:data/$PROY  (otro OK)
  2. Rellenar GAME_DIR en tools/local.env.
  3. Abrir Claude Code en $DST y pegar los bloques de _VitaComun/PROMPT_INICIO.md.
EOF
