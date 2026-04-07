# Showing how to connect to an API using Python

import requests

base_url = "https://pokeapi.co/api/v2/"

def getPokemonInfo(name):
    url = f"{base_url}/pokemon/{pokemonName}"
    response = requests.get(url)                    

    if response.status_code == 200:             # 200 response code means its a good url ---- 404 means not found
        pokemon_data = response.json()
        return pokemon_data
    else: 
        print(f"Failed to retrieve data {response.status_code}")

pokemonName = 'pikachu'

getPokemonInfo(pokemonName)
pokemon_info = getPokemonInfo(pokemonName)


if pokemon_info:
    print(f"Name: {pokemon_info['name'].capitalize()}")
    print(f"ID: {pokemon_info['id']}")
    print(f"Height: {pokemon_info['height']}")
    print(f"Weight: {pokemon_info['weight']}")