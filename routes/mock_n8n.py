from flask import Blueprint, request, jsonify

mock_n8n_bp = Blueprint("mock_n8n", __name__)


@mock_n8n_bp.route("/mock-n8n", methods=["GET"])
def mock_n8n():
    telephone = request.args.get("telephone")
    message = request.args.get("message")

    return jsonify({
        "success": True,
        "message": "Mock n8n recebeu o envio.",
        "received": {
            "telephone": telephone,
            "message": message
        }
    }), 200