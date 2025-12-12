from flask import Blueprint

# CONTROLLERS
from ..controllers.types.types_controller import get_all_types, get_type_by_id, create_type, update_types_by_id, delete_types_by_id

# Prefijo
types = Blueprint("types", __name__, url_prefix="/types")

# Endpoint llamar todos los types
@types.get("/get-all-type")
def get_all_types_route():
    return get_all_types()

# Endpoin llamar type by id
@types.get("/get-type/<int:id>")
def get_type_by_id_route(id):
    return get_type_by_id(id)

# Endpoint crear un type
@types.post("/create-type")
def create_type_route():
    return create_type()

# Endpoint update type by id
@types.patch("/update-type/<int:id>")
def update_types_by_id_route(id):
    return update_types_by_id(id)

# Endpoint eliminar type by id
@types.patch("/delete-type/<int:id>")
def delete_types_by_id_route(id):
    return delete_types_by_id(id)
