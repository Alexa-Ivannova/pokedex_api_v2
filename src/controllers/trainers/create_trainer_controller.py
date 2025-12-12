from flask import jsonify

def create_trainer():
    try:
        return jsonify({
            "status": 200,
            "message": "Create route create trainer is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500