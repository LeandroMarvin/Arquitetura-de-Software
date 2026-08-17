# app.py
# Ponto de entrada: só monta o servidor Flask e registra as rotas.

from flask import Flask
from routes.pedidos_routes import pedidos_bp

app = Flask(__name__)
app.register_blueprint(pedidos_bp)

PORTA = 3001
if __name__ == '__main__':
    app.run(port=PORTA)
