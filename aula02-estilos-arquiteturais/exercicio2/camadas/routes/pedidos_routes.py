# routes/pedidos_routes.py
# Única camada que sabe sobre HTTP: ler request, montar response.
# Não calcula total, não decide estoque nem pagamento — só traduz
# HTTP <-> chamada de serviço.

from flask import Blueprint, request, jsonify
from services import pedido_service

pedidos_bp = Blueprint('pedidos', __name__)


@pedidos_bp.post('/pedidos')
def criar_pedido():
    try:
        dados = request.get_json()
        pedido = pedido_service.criar_pedido(dados.get('clienteId'), dados.get('itens'))
        return jsonify(pedido), 201
    except pedido_service.ErroDeNegocio as erro:
        return jsonify({'erro': erro.mensagem}), erro.status_code
    except Exception:
        return jsonify({'erro': 'Erro interno do servidor'}), 500


@pedidos_bp.get('/pedidos/<int:pedido_id>')
def buscar_pedido(pedido_id):
    try:
        pedido = pedido_service.buscar_pedido(pedido_id)
        return jsonify(pedido)
    except pedido_service.ErroDeNegocio as erro:
        return jsonify({'erro': erro.mensagem}), erro.status_code
