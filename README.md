# 💸 Controle de Gastos

Programa de terminal em Python para registrar e acompanhar gastos pessoais.
É o meu primeiro projeto de Python, feito para praticar os fundamentos da linguagem.

## Funcionalidades

- **Adicionar gasto**: descrição, valor e categoria
- **Listar gastos**: tabela formatada com todos os registros
- **Ver total gasto**: *em desenvolvimento*

## Como rodar

Você precisa do [Python 3](https://www.python.org/downloads/) instalado.

```bash
git clone https://github.com/rPardini13/controle-gastos.git
cd controle-gastos
python Projeto1_ControleGastos.py
```

## Exemplo de uso

```
=== Controle de Gastos ===
1 - Adicionar Gastos
2 - Listar Gastos
3 - Ver total Gasto
0 - Sair

Selecione uma das opções:2
=== Controle de Gastos ===
===Lista de Gastos ===
Descrição            Valor      Categoria
---------------------------------------------
Mercado        : R$    250.0     - Alimentação
Uber           : R$     32.5     - Transporte
```

## O que pratiquei

- Laços (`while`) e menus com `if` / `elif` / `else`
- Entrada de dados com `input()` e conversão de tipos (`int`, `float`)
- Listas e dicionários para guardar os registros
- Formatação de texto com f-strings (alinhamento `<`, `^`)

## Próximos passos

- [ ] Calcular o total gasto (opção 3)
- [ ] Total por categoria
- [ ] Tratar entradas inválidas (ex.: letra no lugar de número)
- [ ] Salvar os gastos em arquivo CSV para não perder ao fechar
- [ ] Analisar os gastos com pandas e gerar gráficos
