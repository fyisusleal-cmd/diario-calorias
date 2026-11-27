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

## Progreso
- Resumen semanal (promedio de kcal y macros de los días con registro, días registrados, peso y cambio contra la semana anterior).
- Registro de peso por día, gráfica de peso (últimos 30 registros) y barras de 7 días contra la meta.

## Perfil
- **Asistente de meta en 4 pasos** (Datos, Esfuerzo, Objetivo, Resultado). Ver [[Calculador de metas]].
- Ajuste manual de meta.
- Recordatorios (solo en la app instalada): comidas a 3 horas elegibles y agua cada 2 horas de 10:00 a 20:00.
- Respaldo en archivo (guardar y restaurar) y aviso si pasan 14 días sin respaldo.
- Versión instalada y botón para buscar actualización.

## Actualizaciones
- Al abrir con internet consulta `releases/latest` de GitHub. Si el número de versión es mayor, muestra una tarjeta en Hoy con "Guardar respaldo" y "Descargar actualización". Ver [[Compilación y versiones]].
