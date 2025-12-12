from flask import jsonify

def update_capture_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Create route update capture by id is successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500