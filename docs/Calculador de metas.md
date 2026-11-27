# Calculador de metas

Volver a [[Inicio]]. Código: `calcGoal()` en `www/index.html`. Todo se redondea a enteros por línea y el total es la suma de los enteros mostrados.

## Gasto (TDEE)
1. **Metabolismo basal** (Mifflin-St Jeor): `10×peso + 6.25×estatura − 5×edad + 5` (hombre) o `− 161` (mujer).
2. **Actividad diaria:** `basal × (factor − 1)`. Factores: 1.2 sedentario, 1.3 ligero, 1.4 activo, 1.5 muy activo.
3. **Fuerza:** `(MET − 1) × peso × (min ÷ 60) × días ÷ 7`. MET promedio de toda la sesión (descansos incluidos, ajustado a la baja): 2.5, 3.3, 3.8, 4.3 según RIR 4+, 2-3, 1-2, 0-1.
4. **Otras actividades:** misma fórmula con su MET aproximado (caminata plana 3.5, cuesta arriba 5.3, cuesta abajo 3.3, trotar 7, correr 9.8, bici 6.8, nadar 6, HIIT 8, yoga 2.5, deporte 6).
5. TDEE = suma de 1 a 4.

## Objetivo
- **Déficit:** ritmo 0.25, 0.5 o 0.75 % del peso por semana. Calorías por día = `kg por semana × 7700 ÷ 7`. Piso de seguridad: el mayor entre 1,500 (hombre) o 1,200 (mujer) y 90 % del basal.
- **Volumen:** 0.15, 0.3 o 0.5 % del peso por semana, con la misma conversión.
- **Recomposición:** 0 %, −5 % o −10 % del TDEE.
- **Mantener:** TDEE; ignora velocidad.
- Calorías objetivo = redondeo a decenas.

## Macros
- Proteína: g por kg según objetivo y velocidad (déficit 2.0, 2.2, 2.4; recomposición 2.2, 2.2, 2.4; volumen 1.8; mantener 1.6, o 1.8 si entrena 3 días o más), con tope de 40 % de las calorías.
- Grasa: el mayor entre 0.8 g por kg y 22 % de las calorías (25 % en volumen).
- Carbohidratos: lo que sobra, `(kcal − 4P − 9G) ÷ 4`.
- Fibra: 14 g por cada 1,000 kcal.

## Tiempo estimado
`semanas = |peso meta − peso| ÷ |cambio semanal|`, con cambio semanal = `(kcal objetivo − TDEE) × 7 ÷ 7700`. Es una estimación: el gasto cambia con el peso.

## Avisos
IMC bajo con déficit o recomposición, IMC alto con volumen, menos de 2 días de fuerza con volumen o recomposición, edad menor de 18 o mayor de 65, límite de seguridad aplicado, ejercicio mayor al 20 % del gasto (suele sobreestimarse).

## Nota
Si se cambian los MET o los factores, actualizar esta página y revisar los textos de `explain()`.
