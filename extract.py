import requests

base_url = "https://pokeapi.co/api/v2/"


# Teste de conexão com a API
def connect():

    response = requests.get(base_url)

    if response.status_code == 200:
        print("Conectado!")
    else:
        print(response)


# Retorna JSON com dados
def get_pokemon_data(name):

    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data


# Valida infom do pokemon
def pokemon_info(pokemon, info):
    return print(f"{pokemon[info]}")


# Retorna todos os movimentos
def pokemon_moves(pokemon):

    moves = []
    moves_info = pokemon["moves"]

    for move in moves_info:
        moves.append(move["move"]["name"])

    for i, move in enumerate(moves):
        print(f"Move: {i} -> {move}")


name = input("Digite o pokemon: ").strip().lower()
pokemon = get_pokemon_data(name)

try:
    pokemon_moves(pokemon)
except:
    print("Erro!")
else:
    pokemon_moves(pokemon)
finally:
    print("Encerrado!")
