
from flask import Flask, jsonify

app = Flask(__name__)

documentos = [
    {"id": 1, "nombre": "Manual de procedimientos", "categoria": "Administración"},
    {"id": 2, "nombre": "Formulario de solicitud", "categoria": "Recursos Humanos"},
    {"id": 3, "nombre": "Protocolo de seguridad", "categoria": "Prevención"},
    {"id": 4, "nombre": "Inventario de equipos", "categoria": "Informática"}
]

@app.route("/api/documentos")
def obtener_documentos():
    return jsonify(documentos)

@app.route("/health")
def verificar_estado():
    return jsonify({"estado": "ok", "servicio": "api-documentos"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
