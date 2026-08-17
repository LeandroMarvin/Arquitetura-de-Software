# Comparativo: Monolítico → Camadas (N-Tier)

Usando a tabela ATAM da Figura 5 como referência, a refatoração de
`pedidos_monolito.py` para o estilo em camadas melhora principalmente a
**manutenibilidade**: a rota original misturava cinco responsabilidades
(validação, estoque, cálculo, cobrança, persistência) num só bloco de
código, e uma mudança em qualquer uma delas exigia reler a função
inteira para garantir que nada mais quebrou. Agora cada regra vive em
um só lugar — por exemplo, trocar a regra de aprovação de pagamento
(hoje `total > 0`, uma simulação) por uma chamada a um gateway real
mexe só em `_processar_pagamento`, dentro de `pedido_service.py`, sem
tocar em validação, estoque ou na rota HTTP. Em compensação, o custo
que aumenta é a **curva de aprendizado do time**: seguir o caminho de
uma requisição agora exige acompanhar três arquivos (rota → serviço →
repositório) em vez de ler uma função só, de cima a baixo. Atributos
como **escalabilidade** e **complexidade operacional** não mudam em
relação ao monolito — segundo a Figura 5, o estilo em camadas continua
com deploy único (não independente) e complexidade operacional baixa:
apesar da separação interna, ainda é um só processo Flask na porta
3001, então escalar qualquer camada isoladamente (por exemplo, só o
processamento de pagamento) continua exigindo escalar o processo
inteiro.
