# Calculador de metas

Volver a [[Inicio]]. Código: `calcGoal()` en `www/index.html`. Todo se redondea a enteros por línea y el total es la suma de los enteros mostrados.

## Gasto (TDEE)
1. **Metabolismo basal.** Adultos: Mifflin-St Jeor, `10×peso + 6.25×estatura − 5×edad + 5` (hombre) o `− 161` (mujer). **Menores de 18:** Schofield (OMS, 10 a 18 años), `17.686×peso + 658.2` (hombre) o `13.384×peso + 692.6` (mujer). Con 94.2 kg y 177 cm a los 17 años da 2,324 kcal, contra 1,968 de Mifflin. Se muestra la comparación pero no se suma.
2. **Actividad diaria:** `basal × (factor − 1)`. Factores por pasos al día: 1.2 (menos de 5,000), 1.3 (5,000 a 8,000), 1.4 (8,000 a 12,000), 1.5 (más de 12,000 o trabajo físico). **No incluye** entrenamiento ni las caminatas listadas. Si se elige 1.4 o más junto con ejercicio, el asistente avisa de posible conteo doble.
3. **Fuerza:** `(MET − 1) × peso × (min ÷ 60) × días ÷ 7`. MET promedio de toda la sesión (descansos incluidos, ajustado a la baja): 2.5, 3.3, 3.8, 4.3 según RIR 4+, 2-3, 1-2, 0-1.
4. **Otras actividades:** misma fórmula con `veces por semana`. MET fijo: trotar 7, correr 9.8, bici 6.8, nadar 6, HIIT 8, yoga 2.5, deporte 6. **Caminatas:** ecuación del ACSM, `MET = (0.1×v + 1.8×v×pendiente + 3.5) ÷ 3.5` con `v` en m/min; velocidad por defecto 5 km/h e inclinación 5 % si no se indican (se marcan como supuesto). Una bajada se calcula como plano.
5. TDEE = suma de 1 a 4. Se muestra también TDEE ÷ basal (lo habitual es 1.4 a 2.2; arriba de 2.2 se avisa sobreestimación).

## Objetivo
- **Déficit:** ritmo 0.25, 0.5 o 0.75 % del peso por semana. Calorías por día = `kg por semana × 7700 ÷ 7`. Piso de seguridad: el mayor entre 1,500 (hombre) o 1,200 (mujer) y 90 % del basal.
- **Volumen:** 0.15, 0.3 o 0.5 % del peso por semana, con la misma conversión.
- **Recomposición:** 0 %, −5 % o −10 % del TDEE.
- **Mantener:** TDEE; ignora velocidad.
- Calorías objetivo = redondeo a decenas.

## Menores de 18 años
- Se detecta por la edad. No se calculan déficits: elegir déficit se convierte en recomposición en mantenimiento, y volumen rápido baja a normal.
- Avisos: puede seguir creciendo, no hay déficit, el IMC se interpreta con percentiles y no con rangos de adultos, consultar a un nutriólogo deportivo especializado en adolescentes. No se usan los avisos de IMC de adultos.
- Proteína 1.6 g por kg (rango 1.4 a 2.0), grasa 28 % de las calorías (rango 25 a 35 %), fibra con tope de 38 g.

## Macros
- Proteína en g por kg de peso total. Adultos: déficit 1.8, 2.0, 2.2 (lento, normal, rápido); recomposición igual; volumen 1.6, 1.8, 1.8; mantener 1.4, o 1.6 si entrena 3 días o más. Máximo 2.2 g por kg y 35 % de las calorías. Antes llegaba a 2.4: era innecesario.
- Grasa: el mayor entre 0.8 g por kg y 25 % de las calorías (28 % en menores).
- Carbohidratos: lo que sobra, `(kcal − 4P − 9G) ÷ 4`, y se muestra en g por kg (5 a 8 g por kg con entrenamiento intenso de más de 1 hora).
- Fibra: 14 g por cada 1,000 kcal.

## Tiempo estimado
`semanas = |peso meta − peso| ÷ |cambio semanal|`, con cambio semanal = `(kcal objetivo − TDEE) × 7 ÷ 7700`. Es una estimación: el gasto cambia con el peso.

## Transparencia del resultado
El paso Resultado muestra el desglose línea por línea y cinco secciones: datos usados, suposiciones, fuentes de incertidumbre, revisión de doble conteo y datos que faltan.

## Avisos
IMC bajo con déficit o recomposición, IMC alto con volumen, menos de 2 días de fuerza con volumen o recomposición, edad menor de 18 o mayor de 65, límite de seguridad aplicado, ejercicio mayor al 20 % del gasto (suele sobreestimarse).

## Nota
Si se cambian los MET o los factores, actualizar esta página y revisar los textos de `explain()`.
