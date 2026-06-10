from pymongo import MongoClient
import certifi

# ⚠️ CORRECCIÓN: Colocamos 'StarCareDB' directamente dentro de la URI para forzar la lectura correcta
MONGO_URI = "mongodb+srv://hospital_user:6uRp6vsLTbe8q0Vj@cluster0.tl6s8iq.mongodb.net/StarCareDB?retryWrites=true&w=majority&appName=Cluster0"

try:
    # Conectamos usando los certificados de seguridad para evitar bloqueos de red
    client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
    
    # Apuntamos a la base de datos exacta de tu Atlas
    db = client['StarCareDB']
    print("✅ ¡Conexión exitosa a la base de datos StarCareDB en Atlas!")
except Exception as e:
    print(f"❌ Error crítico de conexión a MongoDB: {e}")