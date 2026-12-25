# Salas de @@JUEGO@@

Listado generado de los datos del juego (solo nombres; nada del juego entra al repositorio) con
`python ../_VitaComun/herramientas/salas/salas_md.py crear` y rellenado con `... salas_md.py rellenar` tras cada
recorrido (guía: `../_VitaComun/guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md`). **No se escribe a mano**, salvo la
columna Notas, que el generador conserva.

Cómo se carga una sala: <!-- variable/grupo/función del motor que dispara el cambio de sala, y archivo de trucos -->

Leyenda: ✅ visto en la Vita (carga y 60 fps) · ⚠️ carga pero baja de 60 fps · ❌ falla · ⬜ sin probar

## Mapa (N salas)

```
(lo genera salas_md.py crear si los nombres son X-Y; si no, se omite)
```

## Estado por sala

| # | Sala | Estado | Carga | fps | Peor frame | Notas |
|---|---|---|---|---|---|---|
| 1 | 0-1 | ⬜ | | | | |

## Salas que no se recorren

<!-- Salas que existen en los datos pero que ningún código carga (restos del desarrollo): cuáles y por qué. -->

## Salas especiales

<!-- Eventos con diálogo, jefes, secretos y teletransportes propios del juego (sala, condición, qué hace).
     Saltar a una de estas por teletransporte puede disparar su escena fuera de orden: anotarlo aquí. -->
