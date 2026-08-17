# repositories/pedido_repository.py
# Única camada que sabe COMO os pedidos são persistidos.

_pedidos = []
_proximo_id = 1


def salvar(dados_pedido):
    global _proximo_id
    pedido = {'id': _proximo_id, **dados_pedido}
    _proximo_id += 1
    _pedidos.append(pedido)
    return pedido


def buscar_por_id(pedido_id):
    return next((p for p in _pedidos if p['id'] == pedido_id), None)


def listar_todos():
    return _pedidos
