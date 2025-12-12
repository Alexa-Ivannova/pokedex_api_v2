from flask import jsonify

def delete_pokemon_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Route delete pokemon by id is successfully"
        })
        
    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500