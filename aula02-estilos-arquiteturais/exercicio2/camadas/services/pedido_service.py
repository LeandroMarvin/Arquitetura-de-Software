# services/pedido_service.py
# Única camada que sabe as REGRAS DE NEGÓCIO de um pedido:
# o que torna um pedido válido, como o total é calculado, quando
# a cobrança é aprovada, e o que acontece com o estoque quando o
# pedido é confirmado. Não sabe nada sobre HTTP nem sobre COMO os
# dados são guardados.

from repositories import estoque_repository, pedido_repository


class ErroDeNegocio(Exception):
    def __init__(self, mensagem, status_code):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status_code = status_code


def _validar_pedido(cliente_id, itens):
    if not cliente_id or not isinstance(itens, list) or len(itens) == 0:
        raise ErroDeNegocio('clienteId e itens são obrigatórios.', 400)


def _verificar_estoque_disponivel(itens):
    for item in itens:
        if not estoque_repository.tem_quantidade_suficiente(item['sku'], item['quantidade']):
            raise ErroDeNegocio(f"Estoque insuficiente para {item['sku']}.", 409)


def _calcular_total(itens):
    return sum(item['precoUnitario'] * item['quantidade'] for item in itens)


def _baixar_estoque_dos_itens(itens):
    for item in itens:
        estoque_repository.baixar_estoque(item['sku'], item['quantidade'])


def _processar_pagamento(total):
    # cobrança simulada — mesma regra do monolito original
    if not (total > 0):
        raise ErroDeNegocio('Pagamento recusado.', 402)


def criar_pedido(cliente_id, itens):
    _validar_pedido(cliente_id, itens)
    _verificar_estoque_disponivel(itens)

    total = _calcular_total(itens)
    _baixar_estoque_dos_itens(itens)
    _processar_pagamento(total)

    return pedido_repository.salvar({
        'clienteId': cliente_id,
        'itens': itens,
        'total': total,
        'status': 'confirmado',
    })


def buscar_pedido(pedido_id):
    pedido = pedido_repository.buscar_por_id(pedido_id)
    if pedido is None:
        raise ErroDeNegocio('Pedido não encontrado.', 404)
    return pedido
