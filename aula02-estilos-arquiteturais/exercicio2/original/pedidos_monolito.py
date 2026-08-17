"""
pedidos_monolito.py
-------------------------------------------------------------
Tradução para Python do pedidos-monolito.js original (Aula 02).
Serviço de Pedidos no estilo MONOLÍTICO: uma única rota mistura
validação, verificação de estoque, cálculo de total, cobrança e
baixa de estoque.

Como executar:
    pip install flask
    python pedidos_monolito.py
-------------------------------------------------------------
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

pedidos = []
estoque = {'teclado-mecanico': 42, 'mouse-gamer': 15, 'monitor-4k': 3}
proximo_id = 1


@app.post('/pedidos')
def criar_pedido():
    global proximo_id
    dados = request.get_json()
    cliente_id = dados.get('clienteId')
    itens = dados.get('itens')

    # validação misturada com a rota
    if not cliente_id or not isinstance(itens, list) or len(itens) == 0:
        return jsonify({'erro': 'clienteId e itens são obrigatórios.'}), 400

    # verificação de estoque misturada com a rota
    for item in itens:
        disponivel = estoque.get(item['sku'], 0)
        if disponivel < item['quantidade']:
            return jsonify({'erro': f"Estoque insuficiente para {item['sku']}."}), 409

    # cálculo de total misturado com a rota
    total = sum(item['precoUnitario'] * item['quantidade'] for item in itens)

    # baixa de estoque misturada com a rota
    for item in itens:
        estoque[item['sku']] -= item['quantidade']

    # "cobrança" simulada, direto na rota
    pagamento_aprovado = total > 0
    if not pagamento_aprovado:
        return jsonify({'erro': 'Pagamento recusado.'}), 402

    pedido = {
        'id': proximo_id,
        'clienteId': cliente_id,
        'itens': itens,
        'total': total,
        'status': 'confirmado',
    }
    proximo_id += 1
    pedidos.append(pedido)
    return jsonify(pedido), 201


@app.get('/pedidos/<int:pedido_id>')
def buscar_pedido(pedido_id):
    pedido = next((p for p in pedidos if p['id'] == pedido_id), None)
    if pedido is None:
        return jsonify({'erro': 'Pedido não encontrado.'}), 404
    return jsonify(pedido)


PORTA = 3001
if __name__ == '__main__':
    app.run(port=PORTA)
