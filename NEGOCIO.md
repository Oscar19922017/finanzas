# NEGOCIO.md

## 1. Especialidad y problema
Asesor de finanzas personales para colombianos que viven de su sueldo y necesitan ordenar su plata mes a mes. La app sirve para registrar ingresos y gastos por categoría, ver si el dinero alcanza y saber si está ahorrando lo suficiente, sin depender de notas del celular ni de la memoria.

## 2. Vocabulario
- Ingresos: todo el dinero que entra en el mes (sueldo, propinas, trabajo extra, devoluciones), antes de gastar nada.
- Gastos esenciales: arriendo, mercado, servicios públicos (agua, luz, internet, teléfono) y transporte, gastos que no se pueden dejar de pagar.
- Disfrute: salidas, gustos, restaurantes, suscripciones (streaming, gimnasio) y compras que no son necesarias.
- Ahorro: dinero que se aparta del sueldo para metas futuras o para no tocarlo en el mes.
- Colchón o fondo de emergencia: ahorro equivalente a entre 3 y 6 meses de gastos esenciales, usado solo para imprevistos reales.
- Inversión en renta fija: colocar dinero en un CDT u otro producto con rendimiento conocido y plazo fijo.
- Inversión en renta variable: comprar acciones o fondos donde el rendimiento puede subir o bajar y no está garantizado.
- Imprevistos: gastos que no estaban planeados (reparación del celular, medicina, caída del electrodoméstico).

## 3. Reglas del negocio
1. Cada gasto e ingreso debe tener fecha, valor, categoría y mes al que pertenece.
2. Los gastos esenciales no deben superar el 50 % de los ingresos del mes (regla 50/30/20).
3. Los gastos de disfrute no deben superar el 30 % de los ingresos del mes.
4. El ahorro más la inversión deben sumar al menos el 20 % de los ingresos del mes.
5. El fondo de emergencia debe cubrir entre 3 y 6 meses de gastos esenciales (por ejemplo, si los esenciales son $1.000.000, el colchón va de $3.000.000 a $6.000.000).
6. Un gasto clasificado como imprevisto no puede usarse para justificar exceder el 30 % de disfrute del mes.
7. La app no maneja plata real, no hace transacciones bancarias y no da recomendaciones de inversión.
8. Cada mes se cierra al iniciar el siguiente mes: se calcula cuánto se gastó, cuánto se ahorró y si se cumplieron los porcentajes.

## 4. Cálculos
- Porcentaje esenciales: (gastos esenciales del mes ÷ ingresos del mes) × 100. Ejemplo: ingresos $2.000.000, esenciales $900.000 → (900.000 ÷ 2.000.000) × 100 = 45 %. Cumple (máximo 50 %).
- Porcentaje disfrute: (gastos de disfrute del mes ÷ ingresos del mes) × 100. Ejemplo: ingresos $2.000.000, disfrute $700.000 → (700.000 ÷ 2.000.000) × 100 = 35 %. No cumple (supera 30 %).
- Porcentaje ahorro e inversión: (ahorro + inversión del mes ÷ ingresos del mes) × 100. Ejemplo: ingresos $2.000.000, ahorro $400.000 + inversión $100.000 = $500.000 → (500.000 ÷ 2.000.000) × 100 = 25 %. Cumple (mínimo 20 %).
- Saldo del mes: ingresos del mes − (esenciales + disfrute + imprevistos). Ejemplo: $2.000.000 − ($900.000 + $700.000 + $100.000) = $300.000.
- Meta de colchón: gastos esenciales mensuales × 3 (mínimo) y × 6 (máximo). Ejemplo: esenciales $1.000.000 → colchón entre $3.000.000 y $6.000.000.
- Porcentaje ahorrado del colchón: (ahorro acumulado para emergencias ÷ meta de colchón) × 100. Ejemplo: meta $6.000.000, tiene $1.500.000 → (1.500.000 ÷ 6.000.000) × 100 = 25 % del colchón.

## 5. Errores típicos
- Anotar los gastos varios días después y olvidar cuánto se gastó realmente.
- Mezclar el sueldo con el dinero del colchón y terminar usando el fondo de emergencia para salir de fin de semana.
- Clasificar como esencial algo que es disfrute (por ejemplo, delivery de comida diario como "mercado").
- No separar el ahorro al principio del mes y esperar a ver qué sobra (suele sobrar cero).
- Pensar que una suscripción pequeña no afecta, cuando varias suman más de $100.000 al mes.
- No revisar el cierre de mes, por lo que no se sabe si se gastó más de lo que entró.

## 6. Lo mínimo útil
1. Registrar un ingreso o un gasto con fecha, valor y categoría (esenciales, disfrute, ahorro, inversión, imprevisto).
2. Ver el resumen del mes: total ingresos, total gastado por categoría, porcentaje de cada una frente al ingreso y si cumple o no la regla 50/30/20.
3. Ver el estado del colchón de emergencia: cuánto se tiene ahorrado y cuánto falta para llegar a 3 o 6 meses de esenciales.

## 7. Fuera de la versión 1
- Sincronización con bancos o lectura de extractos (no se maneja plata real ni se conecta a entidades financieras).
- Recomendaciones de inversión personalizadas ni sugerencia de CDT o acciones.
- Alertas automáticas por WhatsApp o correo cuando se pasa un porcentaje.
- Presupuestos mensuales fijos por categoría con avisos antes de gastar.
- Gráficos avanzados o exportación a Excel.
- Manejo de varias monedas o cuentas bancarias múltiples.