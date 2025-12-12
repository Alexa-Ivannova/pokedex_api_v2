from flask import jsonify

def get_type_by_id(id):
    try:
        return jsonify({
            "status": 200,
            "message": "Create route get type by id is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e) 
        }), 500
    