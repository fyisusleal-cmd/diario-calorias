# Errores a evitar

Volver a [[Inicio]].

1. **`render()` reconstruye todo el HTML.** Se pierde lo que se esté escribiendo. Por eso las hojas inferiores viven en `#sheet` aparte y el asistente guarda su estado en `W`. No llamar `render()` mientras el usuario escribe.
2. **Estado del asistente (`W`):** se reinicia en `null` al guardar la meta y al restaurar un respaldo. Si no, quedan datos viejos.
3. **Peso meta contrario al objetivo:** al cambiar de objetivo se borra si no tiene sentido.
4. **Nutrientes ya multiplicados por `q`.** Al editar porciones se recalcula desde la base (`total ÷ q`), no desde el total editado.
5. **Registros viejos sin `q`, `sv` ni extras:** mantener `entryLabel` y `nz()`.
6. **Cámara:** `getUserMedia` solo funciona en la app con el permiso `CAMERA` en el manifiesto (lo parcha el flujo). Si falla, se cae al selector de fotos.
7. **Open Food Facts:** puede fallar o no tener el producto. Siempre se muestra el formulario manual y se pide revisar con la etiqueta.
8. **Recordatorios:** ids 100 a 199 reservados. Se cancelan los propios y se reprograman. Si el permiso se niega, solo se avisa.
9. **Diseño:** solo negro y grises, sin emojis, un solo tema oscuro. El estado "de más" se distingue con gris medio y texto.
10. **Alimentos comunes:** son promedios que escribí yo. Mantener la etiqueta "Aprox." y avisar siempre que se editen con la etiqueta real.
11. **ZXing** se copia de `node_modules` con `npm run web`. Si falta `www/vendor/zxing.min.js`, el escáner en vivo no arranca.
12. **Sin cuentas ni nube:** no volver a usar APIs de Claude (`db`, `user`). Eso era de la versión de prueba como página.

13. **Al restaurar un respaldo hay que reconstruir `S` completo, con `meta:{}`, `train` y `customEx`.** Una versión dejó `S.meta` sin definir y habría roto las pantallas tras restaurar. Si se agrega un campo al estado, agregarlo también en `restoreBackup()`.
14. **No usar fórmulas ni umbrales de adultos para menores de 18** (Mifflin, déficits, rangos de IMC). Ver [[Calculador de metas]].
15. **No inventar valores por defecto del usuario.** Las caminatas no traen minutos ni frecuencia precargados; si falta velocidad o inclinación se usa un valor y se marca "supuesto".
16. **No calificar el volumen de entrenamiento solo por el número de series.** Las observaciones deben considerar RIR, experiencia, sueño y rendimiento.
17. **No sacar conclusiones del peso de un solo día:** usar el promedio de 7 días.
18. Las series del gym se editan en silencio (`gsChange`) para no perder el foco; solo se vuelve a dibujar al agregar o quitar series o ejercicios.

19. **No dar por buena la firma sin comprobarla.** Se afirmó que las actualizaciones se instalaban encima, pero cada APK iba con una llave distinta. Comprobar siempre con `keytool -printcert -jarfile app.apk` que el SHA256 coincide con `signing/debug.keystore`. El flujo ya lo verifica.

20. **Gym:** las series se editan en silencio (`gsChange`); acciones como ✓, calentamiento o agregar serie sí vuelven a dibujar. Los temporizadores usan `setInterval` y solo actualizan `#wk-timer` y `#rest-t`, nunca llaman a `render()`.
21. El nombre del ejercicio es la clave del historial y de los récords. Renombrar un ejercicio propio separa su historial.
22. Al agregar estado nuevo (como `routines`), incluirlo en `S`, `loadAll`, el respaldo y `restoreBackup`.

23. **Gym tranquilo:** no agregar controles a la vista principal. Lo avanzado va en ⋯, en menús plegables o en hojas. Ver la regla en `CLAUDE.md`.
24. **Constructor de ejercicios:** no volver a una lista fija. Cualquier ejercicio nuevo se agrega como movimiento en `MOVES` con sus equipos y detalles. Si un movimiento ya incluye el equipo en su nombre (por ejemplo "Remo en polea"), usar `plain:true` para evitar "con polea" repetido.
25. Al guardar la configuración semanal hay que poner `gsetup=null` **antes** de `putRoutines`, porque ese método vuelve a dibujar y mostraría otra vez el formulario.
26. Los ejercicios de la biblioteca guardan su músculo (`pm`, `sm`) dentro de cada registro: así el historial se entiende aunque cambie la biblioteca.

27. **Alimentos base y micronutrientes:** son promedios de tablas (USDA y similares) escritos a mano en `BASE_TXT`. Cada línea debe tener exactamente 21 campos y las calorías deben ser coherentes con los macros (4 P + 4 C + 9 G). Validar con un script al agregar alimentos. Siempre decir en pantalla que son valores promedio.
28. Un registro con `bn` se edita en **gramos** y se recalcula desde `BASE`; un registro sin `bn` se edita en porciones. Al editar hay que reescalar también `mi`.
29. **Meta por tipo de día:** el promedio semanal debe quedar igual a la meta base. Con `T` días de entreno, `D` la diferencia, entreno = base + D·(7−T)/7 y descanso = base − D·T/7. No repartir el exceso solo en los días de descanso (con 6 días de entreno daba un recorte enorme).
30. Para que escribir en la búsqueda no pierda el foco, las listas se actualizan por separado (`#flist`, `#di-box`, `#bf-list`) y no con `renderSheet()`.
31. Los controles dentro de `label.f` heredaban el color gris: mantener la regla `label.f input … {color:var(--ink)}`.

## Después de cada función o etapa
Optimizar antes de subir: quitar código muerto, simplificar lo repetido, revisar restos de funciones anteriores, comprobar sintaxis y el flujo principal, y **actualizar estas notas**.
