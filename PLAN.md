# PLAN.md — Control financiero personal

## 1. Archivos

- **app.py**: crea la app de Flask en una variable llamada `app` y registra los controladores. Punto de entrada (`python app.py`).
- **controllers/**: rutas que reciben cada clic. Cada controlador llama al modelo y devuelve una plantilla o redirige; no lleva SQL.
  - `controllers/movimientos.py`: formulario de registro, guardar movimiento y listado del mes (historia 1).
  - `controllers/resumen.py`: resumen mensual con totales, porcentajes y semáforo (historia 2).
  - `controllers/colchon.py`: estado del colchón de emergencia (historia 3).
- **models/datos.py**: modelo de datos. Solo usa `sqlite3`. Crea la tabla `movimientos` y la base `datos.db` sola al arrancar si no existe. Funciones para insertar y consultar movimientos.
- **models/reglas.py**: reglas del negocio. Validaciones (fecha y valor no vacíos), totales por categoría, porcentajes sobre ingresos, semáforo verde/rojo, colchón, meses cubiertos. Sin SQL.
- **templates/**: páginas HTML con plantillas Jinja2. Solo muestran lo que reciben; no calculan.
  - `base.html`: plantilla base con menú y textos en español.
  - `nuevo_movimiento.html`: formulario para registrar ingreso o gasto.
  - `lista_movimientos.html`: lista de movimientos del mes.
  - `resumen_mes.html`: resumen mensual con semáforo.
  - `colchon.html`: estado del colchón de emergencia.
- **static/estilos.css**: apariencia de la app, apta para celular.
- **requirements.txt**: solo `flask`.
- **datos.db**: base de datos SQLite (se crea sola al arrancar; no es un archivo fuente).

## 2. Datos

- **movimientos** (tabla en `datos.db`):
  - `id` (entero, clave primaria)
  - `fecha` (fecha)
  - `tipo` (texto: `ingreso` / `gasto`)
  - `descripcion` (texto)
  - `valor` (entero, pesos colombianos)
  - `categoria` (texto: `esenciales` / `disfrute` / `ahorro e inversion` / `imprevistos`; solo para gastos; NULL para ingresos)
  - `mes` (texto, formato `YYYY-MM`, se deriva de la fecha al guardar)
  - `creado_en` (fecha y hora)
  - Ejemplo: `id=1, fecha=2026-05-10, tipo=gasto, descripcion=Mercado, valor=120000, categoria=esenciales, mes=2026-05, creado_en=2026-05-10 09:30:00`
- **categorías** (no hay tabla aparte; son valores válidos del campo `categoria`): `esenciales`, `disfrute`, `ahorro e inversión`, `imprevistos`. Los ingresos no llevan categoría.
- **Datos calculados** (no se guardan): colchón de emergencia (suma de gastos con categoría `ahorro e inversión`), meta 3 a 6 meses de esenciales, meses cubiertos, porcentaje alcanzado.

## 3. Tareas

Historia 1 — Registrar ingresos y gastos (debe construirse y probarse sola):
- [x] T1 (datos): `models/datos.py` — crea la tabla `movimientos` y `datos.db` al arrancar si no existe; insertar y listar movimientos por mes. Cumple 1.1 y 1.2.
- [x] T2 (backend): `models/reglas.py` — valida que fecha y valor no estén vacíos y calcula el mes `YYYY-MM`. Cumple 1.2 y 1.3.
- [x] T3 (backend): `app.py` y `controllers/movimientos.py` — rutas del formulario, guardar movimiento y ver lista del mes. Cumple 1.1 y 1.2.
- [x] T4 (frontend): `templates/nuevo_movimiento.html` y `templates/lista_movimientos.html` — formulario con tipo ingreso/gasto, categoría solo para gasto, mensaje de error y lista. Cumple 1.1, 1.2 y 1.3.

Historia 2 — Resumen del mes con regla 50/30/20 y semáforo:
- [ ] T5 (backend): `models/reglas.py` y `controllers/resumen.py` — totales por categoría, porcentajes sobre ingresos y semáforo verde/rojo. Cumple 2.1, 2.2, 2.3 y 2.4.
- [ ] T6 (frontend): `templates/resumen_mes.html` — muestra totales, porcentajes y semáforo por categoría. Cumple 2.1 y 2.2.

Historia 3 — Colchón o fondo de emergencia:
- [ ] T7 (backend): `models/reglas.py` y `controllers/colchon.py` — ahorro acumulado, meta 3 a 6 meses de esenciales, meses cubiertos y porcentaje alcanzado. Cumple 3.1, 3.2 y 3.3.
- [ ] T8 (frontend): `templates/colchon.html` — muestra colchón, meses cubiertos y mensaje si falta empezar. Cumple 3.1, 3.2 y 3.3.

Transversal:
- [ ] T9 (frontend): `static/estilos.css` — apariencia que se ve bien en celular; textos en español.
- [ ] T10 (backend): `app.py` y `requirements.txt` — registra controladores, crea base al arrancar, solo `flask`. Cumple definición de terminado (arranca sin errores).

## 4. Decisiones

1. No crear tabla aparte para categorías ni para el colchón: las categorías son valores válidos del campo `categoria` y el colchón se calcula sumando gastos con categoría `ahorro e inversión`, tal como dice SPEC.md (sección 6). Así se respeta exactamente el alcance de la versión 1.
2. Guardar el campo `mes` (`YYYY-MM`) derivado de la fecha al insertar el movimiento, en lugar de calcularlo en cada consulta. SPEC.md exige asignar el mes de la fecha y esto simplifica las consultas del resumen mensual sin repetir lógica en controladores ni plantillas.
3. Poner todas las validaciones y cálculos del negocio en `models/reglas.py` y no en controladores ni plantillas. Cumple la regla de capas de AGENTS.md: los controladores no llevan SQL ni cálculos, y las plantillas solo muestran lo que reciben.

---

**Lista de tareas (resumen):**  
T1 datos (`models/datos.py`: tabla y DB); T2 backend (`models/reglas.py`: validación y mes); T3 backend (`app.py` + `controllers/movimientos.py`: rutas registro y lista); T4 frontend (templates formulario y lista); T5 backend (`models/reglas.py` + `controllers/resumen.py`: resumen y semáforo); T6 frontend (`templates/resumen_mes.html`); T7 backend (`models/reglas.py` + `controllers/colchon.py`: colchón); T8 frontend (`templates/colchon.html`); T9 frontend (`static/estilos.css` responsive); T10 backend (`app.py` + `requirements.txt`: arranque y registro).