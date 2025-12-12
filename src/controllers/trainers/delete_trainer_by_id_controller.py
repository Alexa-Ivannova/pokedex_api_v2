from flask import jsonify

def delete_trainer_by_id(id):
    try:
        return jsonify({
            "status": 500,
            "message": "Create route delete trainer by id is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500