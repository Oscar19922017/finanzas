# app.py
# Punto de entrada de la app Flask.
import os

from flask import Flask, redirect
from models.datos import inicializar_base_de_datos
from controllers.movimientos import movimientos_bp

app = Flask(__name__)

# Crea la base de datos y la tabla si no existen al arrancar.
inicializar_base_de_datos()

# Registra los controladores.
app.register_blueprint(movimientos_bp)


# La raíz "/" redirige a la página de nuevo movimiento.
@app.route("/")
def raiz():
    return redirect("/nuevo-movimiento")


if __name__ == "__main__":
    # Render define la variable PORT; en local, 5000 por defecto.
    puerto = int(os.environ.get("PORT", 5000))
    # Debug solo si FLASK_DEBUG es "1".
    debug = os.environ.get("FLASK_DEBUG") == "1"
    app.run(host="0.0.0.0", port=puerto, debug=debug)
