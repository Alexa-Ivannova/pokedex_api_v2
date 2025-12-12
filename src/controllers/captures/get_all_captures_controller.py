from flask import jsonify

def get_all_captures():
    try:
        return jsonify({
            "status": 200,
            "message": "Create route get all captures is successfully"
        })

    except Exception as e:
        return jsonify({
            "status": 500,
            "error": str(e)
        }), 500