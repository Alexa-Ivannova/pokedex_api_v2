from flask import jsonify

def get_all_pokemon():
    try:
        return jsonify({
            "status": 200,
            "message": "Route get all pokemon is successfully"
        }), 200
    
    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500
    
    
