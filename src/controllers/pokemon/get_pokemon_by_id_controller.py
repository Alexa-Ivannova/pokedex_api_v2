from flask import jsonify

def get_pokemon_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Route get pokemon is succesfully"
        })
    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500