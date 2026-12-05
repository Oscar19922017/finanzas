# SPEC.md — Control financiero personal

## 1. Problema
Una persona que vive de su sueldo en Colombia no tiene un solo lugar donde anotar sus ingresos y gastos mensuales, por lo que olvida cuánto gastó realmente y no sabe si cumple la regla 50/30/20 ni si su fondo de emergencia alcanza. Hoy depende de notas del celular o de la memoria, lo que lleva a mezclar el sueldo con el colchón y a no revisar el cierre de mes.

## 2. Usuarios
Una sola persona que administra su dinero personal, desde su computador. La app se abre con `python app.py` en `http://localhost:5000` y debe verse bien también en un celular.

## 3. Historias de usuario
1. Como persona que administra su dinero personal, quiero registrar un ingreso (fecha, descripción y valor) o un gasto (fecha, descripción, valor y categoría: esenciales, disfrute, ahorro e inversión, imprevistos) para tener todo anotado en un solo lugar.
2. Como persona que quiere cumplir la regla 50/30/20, quiero ver el resumen del mes con el porcentaje de esenciales, disfrute y ahorro/inversión frente a mis ingresos, y un semáforo verde o rojo por categoría, para saber si me estoy pasando.
3. Como persona que quiere tener un fondo de emergencia, quiero ver cuánto tengo ahorrado para el colchón y cuántos meses de gastos esenciales cubre, para saber si falta plata para llegar a 3 o 6 meses.

## 4. Criterios de aceptación

### Historia 1 — Registrar ingresos y gastos
1.1 CUANDO el usuario llena fecha, descripción, valor y (si es gasto) categoría y presiona "Guardar" EL SISTEMA DEBE mostrar el movimiento en la lista del mes correspondiente.
1.2 CUANDO el usuario elige tipo ingreso o gasto y, para gastos, una categoría válida (esenciales, disfrute, ahorro e inversión o imprevistos) EL SISTEMA DEBE aceptar el registro y asignarle el mes de la fecha (formato YYYY-MM); los ingresos se guardan sin categoría.
1.3 SI el usuario deja vacío el valor o la fecha y presiona "Guardar" ENTONCES EL SISTEMA DEBE mostrar un mensaje de error y no guardar el movimiento.

### Historia 2 — Resumen del mes con regla 50/30/20 y semáforo
2.1 CUANDO el usuario abre el resumen de un mes con ingresos registrados EL SISTEMA DEBE mostrar el total de ingresos, el total gastado por categoría y el porcentaje de cada categoría sobre los ingresos (ejemplo: ingresos $2.000.000, esenciales $900.000 → 45 %).
2.2 CUANDO el usuario consulta el resumen de un mes EL SISTEMA DEBE mostrar el semáforo de cada categoría, evaluado con las reglas de cierre de mes: rojo si esenciales supera el 50 %, o disfrute supera el 30 %, o ahorro e inversión es inferior al 20 %; verde en cualquier otro caso.
2.3 SI un gasto está clasificado como "imprevistos" ENTONCES EL SISTEMA DEBE no sumarlo al porcentaje de disfrute para el semáforo de disfrute.
2.4 SI un mes no tiene ingresos registrados ENTONCES EL SISTEMA DEBE mostrar el porcentaje en 0 % (o no mostrar el porcentaje) y no mostrar un error de división por cero.

### Historia 3 — Colchón o fondo de emergencia
3.1 CUANDO el usuario abre el estado del colchón EL SISTEMA DEBE mostrar el ahorro acumulado para emergencias (movimientos de categoría "ahorro e inversión"), la meta mínima (3 meses de esenciales), la meta máxima (6 meses de esenciales) y el porcentaje alcanzado del colchón (ejemplo: esenciales $1.000.000 → colchón entre $3.000.000 y $6.000.000).
3.2 CUANDO el usuario consulta el colchón EL SISTEMA DEBE mostrar cuántos meses de gastos esenciales cubre el ahorro acumulado (ejemplo: esenciales $1.000.000 y colchón $3.000.000 → cubre 3 meses).
3.3 SI no hay ahorro acumulado para emergencias ENTONCES EL SISTEMA DEBE mostrar 0 meses cubiertos y el mensaje de que falta empezar el colchón.

## 5. Alcance
Entra en la versión 1:
- Registro de movimientos: ingresos (fecha, descripción, valor, sin categoría) y gastos (fecha, descripción, valor, categoría y mes).
- Resumen mensual con totales por categoría, porcentajes sobre los ingresos y semáforo verde/rojo por categoría según la regla 50/30/20, evaluado al cierre del mes.
- Estado del colchón de emergencia: ahorro acumulado (categoría "ahorro e inversión"), meta de 3 a 6 meses de esenciales, meses cubiertos y porcentaje alcanzado.
- App Flask en Python, base de datos SQLite (`datos.db`) que se crea sola al arrancar, textos en español, apta para celular.
- Ejemplos y cálculos en pesos colombianos.

No entra en la versión 1:
- Usuarios y contraseñas, ni varios dispositivos o varios usuarios.
- Pagos, transacciones bancarias reales ni sincronización con bancos o extractos.
- Recomendaciones de inversión, sugerencia de CDT o acciones, ni IA.
- Alertas automáticas por WhatsApp o correo.
- Presupuestos fijos por categoría con avisos antes de gastar.
- Gráficos avanzados ni exportación a Excel.
- Varias monedas ni cuentas bancarias múltiples.
- Edición o eliminación de movimientos (solo se agregan).

## 6. Datos
Tabla `movimientos`:
- id (entero, clave primaria)
- fecha (fecha)
- tipo (texto: ingreso / gasto)
- descripcion (texto)
- valor (entero, pesos colombianos)
- categoria (texto: esenciales / disfrute / ahorro e inversion / imprevistos; solo para gastos; NULL para ingresos)
- mes (texto, formato YYYY-MM)
- creado_en (fecha y hora)

El colchón de emergencia se calcula sumando los movimientos de tipo gasto con categoría "ahorro e inversión"; no hay una tabla aparte del colchón.

La base de datos se llama `datos.db` y se crea sola al arrancar la app si no existe. Solo `models/datos.py` usa `sqlite3`.

## 7. Definición de terminado
- Todos los criterios de aceptación se cumplen y se comprueban haciendo clic en el navegador.
- Los datos siguen guardados al cerrar la app y volver a abrirla (persistencia en SQLite).
- La app arranca sin errores con `python app.py` y se abre en `http://localhost:5000`.

## 8. Preguntas abiertas
Todas respondidas y reflejadas en este documento (Criterios de aceptación, Alcance y Datos):
1. Los ingresos no llevan categoría: solo fecha, descripción y valor.
2. El ahorro para el colchón se registra con la categoría "ahorro e inversión" (reserva para gastos esenciales, fondo de emergencia).
3. El semáforo se evalúa al cerrar el mes y se muestra en el resumen mensual.
4. Si no hay ingresos, se muestra el porcentaje en 0 % (o no se muestra) y no hay error de división por cero.
5. No se puede editar ni eliminar movimientos; solo se agregan.
