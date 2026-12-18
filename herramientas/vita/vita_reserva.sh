#!/bin/bash
# Reserva de las PS Vita entre sesiones. La reserva es una carpeta (mkdir es atomico: dos sesiones no la toman a la vez).
#   vita_reserva.sh estado
#   vita_reserva.sh tomar  <numero> "<proyecto>" ["nota"]     (numero = final de la IP)
# Consolas de este PC: reservas_local/consolas.txt (una línea con los números) o la variable VITA_CONSOLAS.
#   vita_reserva.sh soltar <numero> "<proyecto>"
# No conecta con la consola ni la identifica: antes de usarla, "system snapshot" (ver (archivo local, no publicado)).
D="$(cd "$(dirname "$0")/../.." && pwd)/reservas_local"
mkdir -p "$D"
CONSOLAS="${VITA_CONSOLAS:-$(cat "$D/consolas.txt" 2>/dev/null)}"
CONSOLAS="${CONSOLAS:-42 48 57 61 62 63 85}"
valida() { case " $CONSOLAS " in *" $1 "*) ;; *) echo "consola desconocida: $1 (hay: $CONSOLAS)"; exit 2;; esac; }
case "$1" in
  estado)
    for c in $CONSOLAS; do
      if [ -d "$D/$c" ]; then echo ".$c OCUPADA  $(cat "$D/$c/dueno" 2>/dev/null)"; else echo ".$c libre"; fi
    done ;;
  tomar)
    valida "$2"; [ -n "$3" ] || { echo "falta el proyecto"; exit 2; }
    if mkdir "$D/$2" 2>/dev/null; then
      echo "$3 | desde $(date '+%Y-%m-%d %H:%M') | $4" > "$D/$2/dueno"; echo ".$2 reservada para $3"
    else echo ".$2 ya esta ocupada: $(cat "$D/$2/dueno" 2>/dev/null)"; exit 1; fi ;;
  soltar)
    valida "$2"
    [ -d "$D/$2" ] || { echo ".$2 ya estaba libre"; exit 0; }
    [ "$(cut -d'|' -f1 "$D/$2/dueno" | sed 's/ *$//')" = "$3" ] || { echo ".$2 no es de '$3': $(cat "$D/$2/dueno")"; exit 1; }
    rm "$D/$2/dueno" && rmdir "$D/$2" && echo ".$2 libre" ;;
  *) sed -n 2,6p "$0"; exit 2 ;;
esac
