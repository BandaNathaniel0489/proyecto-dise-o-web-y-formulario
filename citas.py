from flask import Blueprint, render_template, request, redirect, url_for
from database import db

citas_bp = Blueprint('citas', __name__)
col = db['ColeccionCitas'] # Nombre exacto de tu Atlas

@citas_bp.route("/citas")
def ver_citas():
    lista_citas = list(col.find())
    
    # Procesamos los IDs de MongoDB para que el HTML de las tablas no se rompa
    for cita in lista_citas:
        cita['id_texto'] = str(cita['_id'])
        
    return render_template("citas.html", citas=lista_citas)

@citas_bp.route("/citas/nueva")
def nueva():
    return render_template("citas.html")

@citas_bp.route("/citas/guardar", methods=['POST'])
def guardar():
    if request.method == 'POST':
        nueva_cita = {
            "paciente": request.form.get('paciente'),
            "medico": request.form.get('medico'),
            "fecha": request.form.get('fecha'),
            "costo": request.form.get('costo')
        }
        col.insert_one(nueva_cita)
        return redirect(url_for('citas.ver_citas'))