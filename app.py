from flask import Flask, jsonify

# Creamos la aplicación Flask
app = Flask(__name__)

# Simulación de inventario (base de datos falsa)
productos = [
    {"id": 1, "nombre": "Laptop HP Victus", "stock": 5},
    {"id": 2, "nombre": "Mouse Logitech", "stock": 20},
    {"id": 3, "nombre": "Teclado Mecánico", "stock": 10}
]

# Endpoint raíz: prueba rápida
@app.get("/")
def home():
    return jsonify(
        mensaje="API de Inventario funcionando en Render ✅",
        endpoint_principal="/api/productos"
    )

# Endpoint REST principal: lista productos
@app.get("/api/productos")
def listar_productos():
    return jsonify(
        descripcion="Lista de productos disponibles",
        total=len(productos),
        data=productos
    )

# Configuración necesaria para Render
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
