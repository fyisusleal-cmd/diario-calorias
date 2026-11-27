# Funciones

Volver a [[Inicio]].

## Hoy
- Navegación por día (anterior, siguiente, ir a hoy).
- Anillo de calorías restantes (gris medio y "kcal de más" si se pasa) y barras de proteína, carbos y grasa contra la meta.
- Línea de fibra, azúcar y sodio del día (fibra con meta).
- Cuatro comidas: Desayuno, Comida, Cena, Snacks. Tocar un registro lo edita; la X lo quita.
- **Agregar** (hoja inferior): "Mis alimentos" (recientes arriba, luego favoritos, luego por último uso y nombre; buscador; porciones decimales) o "Manual" (con opción de guardar el alimento).
- **Recientes:** los últimos 6 registros distintos (nombre y kcal); "Repetir" copia el registro tal cual.
- **Copiar de otro día:** elige fecha origen y comidas; copia con ids nuevos.
- **Editar registro:** nombre, comida, porciones y todos los nutrientes. Cambiar porciones recalcula desde la base por porción.
- Agua: vasos de 250 ml, meta de 8.
- Tarjetas condicionales: meta no definida, actualización disponible, respaldo atrasado.

## Alimentos
- Alimentos propios: nombre, porción, código de barras, kcal, P, C, G, fibra, azúcar, sodio.
- Favoritos con estrella. Etiqueta "Receta" y "Aprox.".
- **Recetas:** ingredientes guardados (con porciones) o a mano; se guarda por porción (total ÷ porciones que rinde) y conserva la lista para editarla.
- **Alimentos comunes:** 44 alimentos de México, valores promedio aproximados, marcados `aprox`. Los que ya existen por nombre se deshabilitan.

## Código de barras
- Cámara en vivo con ZXing (`getUserMedia`), con botón "Elegir foto" como alternativa.
- Código conocido: filtra tus alimentos. Código nuevo: busca en Open Food Facts y precarga el formulario manual.
- Open Food Facts: por porción si trae `serving_quantity`; si no, por 100 g. Sodio en mg (de `sodium_100g` o de `salt_100g` ÷ 2.5).
- Los códigos se comparan sin ceros a la izquierda (UPC-A contra EAN-13).

## Gym (app de rutinas)
Cinco vistas dentro de la pestaña: Entrenar, Rutinas, Historial, Ejercicios y Stats.
- **Entrenar:** si hay plan para hoy, "Hoy toca: Pull" con botón de iniciar; otras rutinas y entrenamiento vacío. Entrenamiento en curso con cronómetro, series con **kg, reps, RIR y ✓**, columna "Anterior" (misma serie de la última vez), sugerencia de progresión, calentamiento (tocar el número de serie), insignia **Récord**, temporizador de **descanso** (usa el descanso de cada ejercicio, con −15, +15 y omitir), notas, "Terminar" (calcula la duración), "Reabrir", "Guardar como rutina" y eliminar. Se puede navegar a otros días para registrar entrenamientos pasados (sin cronómetro).
- **Rutinas:** crear, editar y eliminar rutinas (ejercicios, series, reps mín y máx, descanso, orden). Botón para cargar un ejemplo Push, Pull, Legs. **Plan semanal:** qué rutina toca cada día.
- **Historial:** últimos 40 entrenamientos con series, volumen, duración y récords. Detalle con Editar, Repetir hoy y Eliminar.
- **Ejercicios:** biblioteca con búsqueda y filtro por músculo, ejercicios propios, y detalle con mayor peso, mejor 1RM estimado, mejor volumen, gráfica y últimas sesiones.
- **Stats:** resumen de 7 días por músculo (directas, indirectas, efectivas, sesiones, RIR, descanso), tabla de 8 semanas (sesiones, series, volumen), récords recientes, progreso por ejercicio y contexto (experiencia, sueño). Las observaciones consideran RIR, experiencia, sueño, descanso y rendimiento; nunca califican el volumen solo por el número de series.
- **Vínculo con las calorías:** en Hoy aparece "Hoy toca…" o el resumen del entrenamiento (series, volumen, minutos y kcal estimadas). En el asistente de metas, paso Esfuerzo, el botón "Usar estos datos" toma días por semana, duración y RIR de los últimos 28 días registrados (mínimo 4 entrenamientos).

## Progreso
- Resumen semanal con promedio de kcal y macros de los días con registro, y **peso promedio de 7 días** con cambio contra la semana anterior (no se saca conclusión de un solo día).
- Registro de peso por día. Gráfica con cada registro (línea fina) y promedio móvil de 7 días (línea gruesa).
- Barras de 7 días contra la meta y tabla de promedios de las últimas 6 semanas (kcal, P, C, G, fibra, peso).

## Perfil
- **Asistente de meta en 4 pasos** (Datos, Esfuerzo, Objetivo, Resultado). Ver [[Calculador de metas]]. Para menores de 18 años cambia el comportamiento: sin déficit, con avisos.
- En Esfuerzo las caminatas y otras actividades se agregan una por una con minutos, veces por semana y, en caminatas, velocidad e inclinación. No hay valores por defecto: lo que no se indica se marca como "supuesto".
- Ajuste manual de meta.
- Recordatorios (solo en la app instalada): comidas a 3 horas elegibles y agua cada 2 horas de 10:00 a 20:00.
- Respaldo en archivo (guardar y restaurar) y aviso si pasan 14 días sin respaldo.
- Versión instalada y botón para buscar actualización.

## Actualizaciones
- Al abrir con internet consulta `releases/latest` de GitHub. Si el número de versión es mayor, muestra una tarjeta en Hoy con "Guardar respaldo" y "Descargar actualización". Ver [[Compilación y versiones]].
