from flask import jsonify

def get_all_trainers():
    try:
        return jsonify({
            "status": 200,
            "message": "Create route get all trainers is successfully"
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500