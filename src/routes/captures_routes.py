from flask import Blueprint

# CONTROLADORES
from ..controllers.captures.captures_controller import get_all_captures, get_capture_by_id, create_capture, update_capture_by_id, delete_capture_by_id

# Prefijo
captures = Blueprint("captures", __name__, url_prefix="/captures")

# Endpoint llamar todos las captures
@captures.get("/get-all")
def get_all_captures_route():
    return get_all_captures()

# Endpoint llamar capture by id
@captures.get("get-capture/<int:id>")
def get_capture_by_id_route(id):
    return get_capture_by_id(id)

# Endpoint create capture
@captures.post("/create-capture")
def create_capture_route():
    return create_capture()

# Endpoint update capture
@captures.patch("/update-capture/<int:id>")
def update_capture_by_id_route(id):
    return update_capture_by_id(id)

# Endpoint delete capture
@captures.patch("/delete-capture/<int:id>")
def delete_capture_by_id_route(id):
    return delete_capture_by_id(id)