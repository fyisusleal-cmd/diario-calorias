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
- **Alimentos base incluidos (128):** carnes y pescados, huevo y lácteos, frutas, verduras, cereales y pan, leguminosas, grasas y semillas, bebidas y otros. Cada uno trae calorías, proteína, carbohidratos, grasa, fibra, azúcar, sodio y 9 micronutrientes (calcio, hierro, potasio, magnesio, zinc, vitaminas C, A, B12 y D), por cada 100 g. **No hay que capturar nada**: eliges la cantidad.
- **Cantidad en gramos, kilos o piezas** (piezas cuando el alimento es contable, como huevo, tortilla o plátano), con atajos de porción típica, 100, 200 y 250 g y vista previa de calorías, macros y micronutrientes.
- **Registro rápido:** en "+ Agregar" se busca por nombre (sin acentos) o se navega por categoría. El botón **+** agrega la porción típica sin cerrar la hoja ("Listo (n)" para terminar). La estrella marca favoritos, y los favoritos y más usados salen primero.
- **Platillos:** lo único nuevo que se crea. Se arma con ingredientes de la base (gramos, kilos o piezas de cada uno) o a mano, y rinde N porciones. Guarda calorías, macros y micronutrientes por porción.
- **Alimentos de etiqueta:** productos con código de barras se guardan aparte (por escaneo, búsqueda en internet o captura).
- **Comidas guardadas:** "Guardar como comida" en cada comida del día; se agregan después con un toque desde "+ Agregar".
- Búsqueda de productos por nombre en internet (Open Food Facts, con prioridad a México) cuando no está en la base.

## Sugerencias por comida
Cada comida tiene un menú plegable "Sugerencia": **hora sugerida** (desayuno 7:00 a 9:30, comida 13:00 a 15:30, cena 3.5 a 2 h antes de dormir según tu hora de dormir en Perfil), **tipo de comida**, y lo que va faltando según lo registrado: proteína (con un ejemplo en gramos), fibra, grasas buenas y carbohidratos, con botones de las mejores fuentes (los que más usas primero). En la cena avisa de cafeína, alcohol, mucha azúcar, cena muy grande o grasosa y si la registraste cerca de la hora de dormir, y siempre recuerda qué evitar antes de dormir.

## Código de barras
- Cámara en vivo con ZXing (`getUserMedia`), con botón "Elegir foto" como alternativa.
- Código conocido: filtra tus alimentos. Código nuevo: busca en Open Food Facts y precarga el formulario manual.
- Open Food Facts: por porción si trae `serving_quantity`; si no, por 100 g. Sodio en mg (de `sodium_100g` o de `salt_100g` ÷ 2.5).
- Los códigos se comparan sin ceros a la izquierda (UPC-A contra EAN-13).

## Gym (app de rutinas)
Tres vistas: **Hoy**, **Rutinas** y **Progreso**. Diseño tranquilo: lo avanzado está detrás de ⋯, de menús plegables o de la "i".
- **Primera vez, configuración de la semana:** eliges cuántos días entrenas (1 a 7) y la app sugiere nombres (por ejemplo 6 días: Push, Pull, Legs, Push, Pull, Legs). Marcas qué días entrenas y le pones nombre a cada uno; los demás son descanso. Al guardar crea una rutina por nombre y el plan semanal, y muestra "Hoy toca: …" para empezar. Se puede reconfigurar en Rutinas con "Cambiar días y nombres".
- **Hoy:** botón grande para iniciar la rutina del día, o elegir otra o un entrenamiento vacío. Con el entrenamiento en curso: cronómetro, series con kg (o lastre), reps, RIR y ✓, columna "Anterior", sugerencia de progresión y insignia Récord. Al marcar ✓ empieza el descanso (−15, +15, omitir).
- **Tipos de serie:** tocar el número de la serie abre una lista con la descripción de cada tipo: Normal, Calentamiento (C), Top set (T), Back-off (B), Dropset (D), Al fallo (F) y Rest-pause (RP). El botón **i** del encabezado explica todos los tipos, las superseries y el RIR.
- **Superseries:** en ⋯ del ejercicio se activa "Superserie con el siguiente ejercicio" (se pueden encadenar). Se etiquetan A1, A2… y el descanso solo empieza al terminar el último del grupo. Antes de un dropset no hay descanso y antes de un rest-pause son 20 s.
- **Constructor de ejercicios:** músculo, luego movimiento, luego equipo y por último detalles opcionales (agarre, ancho, banco, posición, lado…). El nombre se arma solo, por ejemplo "Curl de bíceps con mancuernas · Agarre neutro (martillo) · Posición de pie". Hay más de 40 movimientos con sus equipos. Dominadas y fondos permiten lastre (el peso anotado es el lastre extra y el 1RM suma tu peso corporal). Se pueden crear ejercicios propios.
- **Favoritos y más usados:** la estrella (en el ejercicio, en el constructor y en Progreso → Mis ejercicios) los marca. El constructor muestra primero "Tus ejercicios": favoritos y los más usados, y ordena los movimientos por uso.
- **Rutinas:** crear y editar (ejercicios con series y repeticiones como "8-12", orden), plan semanal y botón para cargar el ejemplo Push, Pull, Legs. Una rutina creada en la configuración empieza vacía: al terminar el primer entrenamiento sus ejercicios se guardan en ella, y también se puede "Actualizar rutina con estos ejercicios".
- **Progreso (menús plegables):** Historial (ver, editar, repetir hoy, eliminar), Mis ejercicios, Récords recientes, Volumen por músculo de 7 días con observaciones contextuales, Semanas, Progreso por ejercicio y Tu contexto (experiencia y sueño).
- **Vínculo con las calorías:** en Hoy aparece "Hoy toca…" o el resumen del entrenamiento con kcal estimadas. En el asistente de metas, el botón "Usar estos datos" toma días por semana, duración y RIR de los últimos 28 días.

## Hoy: meta por tipo de día y micronutrientes
- Opcional en Perfil: la meta de calorías cambia entre días de entreno y de descanso (según el plan semanal del Gym). El promedio semanal se mantiene y la diferencia va en carbohidratos. Para menores de 18 solo se permite la opción suave.
- Menú "Micronutrientes del día": totales contra una referencia general por edad y sexo.
- Cada comida muestra calorías y proteína.

## Progreso
- "Reparto del día": promedio de calorías y proteína por comida en 7 días, con observaciones sobre la distribución de la proteína.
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
