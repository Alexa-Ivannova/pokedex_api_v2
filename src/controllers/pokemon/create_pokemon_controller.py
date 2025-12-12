from flask import jsonify, request

def create_pokemon():
    try:
        return jsonify({
            "status": 200,
            "message": "Route create pokemon is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500
    