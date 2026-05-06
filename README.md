# Consumo de API com Python – PokeAPI

Este repositório contém um projeto simples em Python com o objetivo de praticar consumo de API REST, tratamento de respostas e manipulação de dados em formato JSON.

## Objetivo

O projeto realiza uma conexão com a PokeAPI para buscar informações de um Pokémon específico e listar seus movimentos.

## Funcionalidades

* Teste de conexão com a API
* Consulta de dados de um Pokémon pelo nome
* Extração de informações do JSON retornado
* Listagem de todos os movimentos do Pokémon

## Tecnologias utilizadas

* Python
* Biblioteca `requests`

## Estrutura do código

* `connect()` → testa a conexão com a API
* `get_pokemon_data(name)` → busca os dados de um Pokémon
* `pokemon_info(pokemon, info)` → retorna uma informação específica
* `pokemon_moves(pokemon)` → lista todos os movimentos do Pokémon

## Como executar

1. Clone o repositório
2. Instale as dependências:

```
pip install requests
```

3. Execute o script:

```
python main.py
```

4. Digite o nome de um Pokémon quando solicitado

## Exemplo de uso

```
Digite o pokemon: pikachu
Move: 0 -> mega-punch
Move: 1 -> thunder-punch
...
```

## Observações

* O nome do Pokémon deve ser digitado em inglês
* O código contém tratamento básico de erro para falhas na requisição

## Próximos passos (sugestões)

* Tratar erros de forma mais robusta
* Criar interface (CLI ou web)
* Armazenar dados em arquivo ou banco de dados
* Transformar em um pequeno pipeline de dados (extração → transformação → carga)

---

Projeto desenvolvido para fins de estudo e prática de integração com APIs.
