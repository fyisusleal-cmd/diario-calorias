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

## Después de cada función o etapa
Optimizar antes de subir: quitar código muerto, simplificar lo repetido, revisar restos de funciones anteriores, comprobar sintaxis y el flujo principal, y **actualizar estas notas**.
