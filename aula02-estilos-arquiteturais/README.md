# Aula 02 — Níveis de Abstração, Gêneros, Estilos e Padrões

## Exercício 1 — Mapeamento C4 Container
Ver `exercicio1/exercicio1_mapeamento_c4.pdf` — diagrama C4 Container do
sistema escolhido (exemplo: iFood), classificação do estilo predominante
(microsserviços) e justificativa com 2 atributos da tabela ATAM.

## Exercício 2 — Refatoração Prática
Refatoração de `pedidos-monolito.js` (estilo monolítico) para o estilo em
camadas (n-tier), implementada em Python (Flask).

- `exercicio2/original/` — arquivo original (monolítico), traduzido para Python
- `exercicio2/camadas/` — refatoração em `routes/`, `services/`, `repositories/`
- `exercicio2/camadas/COMPARATIVO.md` — parágrafo comparativo usando a tabela ATAM

Para rodar:
```
cd exercicio2/camadas
pip install flask
python app.py
```
