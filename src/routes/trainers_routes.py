from flask import Blueprint

# CONTROLADORES
from ..controllers.trainers.trainers_controller import get_all_trainers, get_trainer_by_id, create_trainer, update_trainer_by_id, delete_trainer_by_id

# Prefijo
trainers = Blueprint("trainers", __name__, url_prefix="/trainers")

# Endpoint llamar todos los trainers
@trainers.get("/get-all")
def get_all_trainers_route():
    return get_all_trainers()    

# Endpoint llamar trainer by id
@trainers.get("/get-trainer/<int:id>")
def get_trainer_by_id_route(id):
    return get_trainer_by_id(id)

# Endpoint crear trainer
@trainers.post("create-trainer")
def create_trainer_route():
    return create_trainer()

# Endpoint update trainer by id
@trainers.patch("update-trainer/<int:id>")
def update_trainer_by_id_route(id):
    return update_trainer_by_id(id)

# Endpoin delete trainer by id
@trainers.patch("delete-trainer/<int:id>")
def delete_trainer_by_id_route(id):
    return delete_trainer_by_id(id)