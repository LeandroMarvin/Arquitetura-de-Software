# repositories/estoque_repository.py
# Única camada que sabe COMO os dados de estoque são guardados.
# Hoje é um dicionário em memória; trocar por uma tabela no Postgres
# não deveria exigir mudar nada fora deste arquivo.

_estoque = {'teclado-mecanico': 42, 'mouse-gamer': 15, 'monitor-4k': 3}


def get_quantidade(sku):
    return _estoque.get(sku, 0)


def tem_quantidade_suficiente(sku, quantidade):
    return get_quantidade(sku) >= quantidade


def baixar_estoque(sku, quantidade):
    _estoque[sku] -= quantidade
