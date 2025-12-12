from flask import jsonify

def update_types_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Create route update types by id is successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "status": 500,
            "message": str(e)
        }), 500