from flask import jsonify

def create_type():
    try:
        return jsonify({
            "status": 200,
            "message": "Create route create type is successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500