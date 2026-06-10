from flask import Blueprint, render_template

# Definimos el Blueprint para el archivo index
index_bp = Blueprint('index', __name__)

# 1. Ruta para el panel principal de StarCare Hospital
@index_bp.route("/")
def home():
    return render_template("index.html")

# 2. Ruta que carga la sección de Personal Clínico dentro del iframe
@index_bp.route("/personal")
def ver_personal():
    return render_template("personal.html")

# 3. Ruta que carga la sección de Inventario de Insumos dentro del iframe
@index_bp.route("/inventario")
def ver_inventario():
    return render_template("inventario.html")