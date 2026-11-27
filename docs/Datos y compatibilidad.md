# Datos y compatibilidad

Volver a [[Inicio]].

Todo se guarda en `localStorage` con el prefijo `cal:`. **Una actualización conserva los datos solo si el APK va firmado con la misma llave** (ver [[Compilación y versiones]]).

## Claves
| Clave | Contenido |
|---|---|
| `cal:profile` | Datos del asistente más la meta (`kcal`, `p`, `c`, `f`, `fib`) |
| `cal:foods` | `{items:[...]}` alimentos y recetas |
| `cal:day-AAAA-MM-DD` | `{entries:[...], water, weight}` |
| `cal:settings` | Recordatorios `{meals, water, t1, t2, t3}` |
| `cal:meta` | `{lastBackup, snooze}` |
| `cal:train-AAAA-MM-DD` | Un entrenamiento por día: `{name, rid, start, end, dur, sleep, notes, exs:[{name, pm, sm, rest, lo, hi, sets:[{w, r, rir, t, done}]}]}` |
| `cal:routines` | `{items:[{id, name, exs:[{name, pm, sm, sets, lo, hi, rest}]}], plan:{0..6: id}}` (0 es domingo) |
| `cal:customex` | `{items:[{name, pm, sm}]}` ejercicios propios |

## Alimento
`id, name, serving, code, kcal, p, c, f, fib, sug, sod` y opcionales `fav, last (marca de tiempo), aprox, recipe:{servings, ing:[{name,label,...nutrientes}]}`.

## Registro del diario
`id, meal (des|com|cen|sna), name, sv (texto de la porción), q (porciones), kcal, p, c, f, fib, sug, sod`.
- Los nutrientes ya vienen **multiplicados por `q`**. La base por porción se obtiene dividiendo entre `q`.
- Los registros viejos (versión 1.0.1 a 1.0.3) tienen `qty` (texto) y no tienen `q`, `sv` ni fibra, azúcar o sodio. El código los lee con `entryLabel` y `nz()`. **No quitar esa compatibilidad.**

## Perfil: campos viejos que se migran en `profDefaults()`
- `obj`: `lose`, `maintain`, `gain` pasan a `def`, `man`, `vol`.
- `days`, `dur` (índice), `inten` pasan a `tdays`, `tmin`, `tint`.
- `act` (factor viejo) ya no se usa.

## Entrenamientos: compatibilidad
- Los de la versión 1.0.8 tienen `routine` (push, pull, legs, otro) y sets sin `t` ni `done`. Se leen sin problema: `wName()` usa `name` o, si falta, `routine`.
- `t:'w'` es calentamiento y no cuenta en volumen, series efectivas ni récords. `start` sin `end` es un entrenamiento en curso (solo hoy).
- Un récord es una serie con 1RM estimado mayor que todas las anteriores del mismo ejercicio (por nombre) en fechas anteriores.

## Actividades extra del asistente (`profile.extra`)
`{k, min, n, sp?, gr?}`: `n` son veces por semana. Los perfiles viejos usaban `days`; se leen como `n`. `sp` (km/h) y `gr` (% de inclinación) solo existen en caminatas y si el usuario los indicó.

## Perfil: campos nuevos
`exp` (0 a 2, experiencia) y `slp` (horas de sueño habituales). El perfil puede existir sin meta (`kcal`): la meta se considera definida solo si hay `kcal`.

## Respaldo
Archivo JSON `{v:4, profile, foods, days, settings, train, customEx, routines}` (los de v:2 y v:3 se restauran igual). Restaurar **borra** todas las claves `cal:` antes de cargar. `meta` no se respalda a propósito.

## Reglas
- Nunca cambiar el nombre de una clave sin migrar.
- Agregar campos nuevos siempre con valor por defecto al leer (`nz()` convierte lo que falte en 0).
