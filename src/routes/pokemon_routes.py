from flask import Blueprint


# CONTROLLERS
from ..controllers.pokemon.pokemon_controller import get_all_pokemon, get_pokemon_by_id, create_pokemon, update_pokemon_by_id, delete_pokemon_by_id

# Prefijo 
pokemon = Blueprint("pokemon", __name__, url_prefix="/pokemon")

# Endpoint llamar todos los pokemon
@pokemon.get("/get-all")
def get_all_pokemon_route():
    return get_all_pokemon()

# Endpoint llamar pokemon por id
@pokemon.get("/get-pokemon/<int:id>")
def get_pokemon_by_id_route(id):
    return get_pokemon_by_id(id)

# Endpoint crear pokemon
@pokemon.post("/create-pokemon")
def create_pokemon_route():
    return create_pokemon()

# Endpoint Actualizar
@pokemon.patch("/update-pokemon/<int:id>")
def update_pokemon_by_id_route(id):
    return update_pokemon_by_id(id)

# Endpoint eliminar
@pokemon.patch("delete_pokemon/<int:id>")
def delete_pokemon_by_id_route(id):
    return delete_pokemon_by_id(id)