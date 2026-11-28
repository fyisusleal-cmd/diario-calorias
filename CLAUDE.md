# Diario de Calorías

App personal (HTML + Capacitor) que se empaqueta como APK con GitHub Actions. Toda la app vive en `www/index.html`.

## Reglas del proyecto

- Idioma: español neutro, tuteo.
- Diseño: principalmente negro (fondo negro puro, texto blanco) y escala de grises. Un solo tema oscuro, sin modo claro.
- **Después de agregar cada función o cerrar cada etapa, haz una pasada de optimización antes de subir:** quitar código muerto o sin uso, simplificar lo repetido, revisar que no queden restos de funciones anteriores, y comprobar que la sintaxis y el flujo principal siguen funcionando.
- Cada push a `main` genera una versión nueva con su APK en Releases. No cambies `signing/debug.keystore`: si cambia, Android no permite actualizar encima y el usuario perdería sus datos. El flujo verifica la firma del APK; si esa verificación falla, no la quites: arregla la firma.
- **Notas del proyecto en `docs/` (bóveda de Obsidian):** lee `docs/Inicio.md` antes de cambiar algo, y actualiza las notas (funciones, datos, errores a evitar) cada vez que agregues o cambies una función. Nunca rompas la compatibilidad de datos descrita en `docs/Datos y compatibilidad.md`.
- **Gym tranquilo y fácil:** la pantalla principal muestra solo lo necesario (lo que toca hoy, el entrenamiento en curso). Lo avanzado va detrás de ⋯, menús plegables o la "i". Los ejercicios se eligen con el constructor por pasos (músculo, movimiento, equipo, detalles), nunca con una lista fija.
- **Alimentación fácil:** los alimentos básicos vienen incluidos en la app con macros y micronutrientes y el usuario solo elige gramos, kilos o piezas. Lo único que el usuario crea son platillos (y productos de etiqueta). No volver a pedirle que capture datos de alimentos comunes.
