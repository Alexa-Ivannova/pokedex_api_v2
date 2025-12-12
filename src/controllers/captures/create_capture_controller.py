from flask import jsonify

def create_capture():
    try:
        return jsonify({
            "status": 200,
            "message": "Create route create capture is sccessfully"
        }), 200

    except Exception as e:
        return jsonify({
            "status": 500,
            "erro": str(e)
        }), 500