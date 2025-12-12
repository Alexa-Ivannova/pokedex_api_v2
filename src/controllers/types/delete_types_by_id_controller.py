from flask import jsonify

def delete_types_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Create route delete types by id is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500