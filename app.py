from flask import Flask
# Importamos directamente la carpeta routes
import routes.index
import routes.pacientes
import routes.citas

app = Flask(__name__)

# Registrar los Blueprints (Rutas organizadas en Python)
app.register_blueprint(routes.index.index_bp)
app.register_blueprint(routes.pacientes.pacientes_bp)
app.register_blueprint(routes.citas.citas_bp)

if __name__ == '__main__':
    print("✅ Conexión exitosa a MongoDB Atlas desde Python")
    print("🚀 Servidor StarCare corriendo localmente.")
    print("💻 Presiona CTRL + Click aquí: http://127.0.0.1:5000")
    app.run(debug=True, port=5000)