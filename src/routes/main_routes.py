from flask import Blueprint
from .pokemon_routes import pokemon
from .types_routes import types
from .trainers_routes import trainers
from .captures_routes import captures

# INSTANCIAR BLUEPRINT (RUTA PRINCIPAL)
main_routes = Blueprint("main_routes", __name__, url_prefix="/api/v1")

# REGISTRANDO TODAS LAS RUTAS 
main_routes.register_blueprint(pokemon)
main_routes.register_blueprint(types)
main_routes.register_blueprint(trainers)
main_routes.register_blueprint(captures)