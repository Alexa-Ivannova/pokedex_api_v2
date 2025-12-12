from flask import jsonify

def update_pokemon_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Route update pokemon is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500