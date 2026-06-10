from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database import db

pacientes_bp = Blueprint('pacientes', __name__)

# Apuntamos a tu colección de pacientes (en minúsculas según la estructura de tu Atlas)
col = db['pacientes']

@pacientes_bp.route("/pacientes")
def ver_pacientes():
    # Traemos todos los registros reales de MongoDB Atlas
    lista_pacientes = list(col.find())
    
    for paciente in lista_pacientes:
        # Convertimos el identificador de MongoDB a texto plano para que los enlaces no se rompan
        paciente['id_texto'] = str(paciente['_id'])
        
    return render_template("pacientes.html", pacientes=lista_pacientes)

@pacientes_bp.route("/pacientes/guardar", methods=['POST'])
def guardar():
    if request.method == 'POST':
        nuevo_paciente = {
            "id_paciente": request.form.get('id_paciente'),
            "nombre": request.form.get('nombre'),
            "apellidos": request.form.get('apellidos'),
            "genero": request.form.get('genero'),
            "fecha_nacimiento": request.form.get('fecha_nacimiento'),
            "tipo_sangre": request.form.get('tipo_sangre'),
            "contacto_emergencia": request.form.get('contacto_emergencia'),
            "seguro_social": request.form.get('seguro_social'),
            "medico_asignado": request.form.get('medico_asignado'),
            "motivo": request.form.get('motivo'),
            "habitacion": request.form.get('habitacion'),
            "medicamento": request.form.get('medicamento'),
            "observaciones": request.form.get('observaciones')
        }
        col.insert_one(nuevo_paciente)
        return redirect(url_for('pacientes.ver_pacientes'))

@pacientes_bp.route("/pacientes/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('pacientes.ver_pacientes'))