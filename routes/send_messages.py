from flask import Blueprint, request, jsonify
from datetime import datetime
from validations.send_messages_validator import validate_sent_messages
from integrations.n8n_client import send_whatsapp_message
from routes.students import students
from routes.templates import templates
from utils.template_parser import parse_template_message

send_messages_bp = Blueprint("send_messages", __name__)

send_messages = [
    {
        "id": 1,
        "studentid": 2,
        "templateId": 1,
        "dateCreated": "2026-08-14 16:56:46"
    },
    {
        "id": 2,
        "studentid": 1,
        "templateId": 1,
        "dateCreated": "2026-08-15 16:56:46"
    },
    {
        "id": 3,
        "studentid": 4,
        "templateId": 3,
        "dateCreated": "2026-08-16 16:56:46"
    },
    {
        "id": 4,
        "studentid": 3,
        "templateId": 2,
        "dateCreated": "2026-08-19 16:56:46"
    }
]


@send_messages_bp.route("/send-message/bulk", methods=["POST"])
def send_message_to_students():
    data = request.get_json() or {}

    error = validate_sent_messages(data)

    if error:
        return error

    students_ids = data.get("studentsIds", [])

    created_messages = []

    template_id = data["templateId"]

    template = next((t for t in templates if t["id"] == template_id), None)

    if not template:
        return jsonify({
            "success": False,
            "message": "Template não encontrado."
        }), 404

    for student_id in students_ids:
        student = next((s for s in students if s["id"] == student_id), None)

        if not student:
            continue

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        telephone = "55" + student["phonenumber"]
        message = parse_template_message(template["message"], student)

        n8n_response = send_whatsapp_message(telephone, message)

        status = "sent" if n8n_response["success"] else "error"

        send_message = {
            "id": len(send_messages) + 1,
            "studentId": student["id"],
            "templateId": template["id"],
            "dateCreated": created_at,
            "status": status,
            "n8nResponse": n8n_response
        }

        send_messages.append(send_message)
        created_messages.append(send_message)

    
    return jsonify({
        "success": True,
        "message": "Mensagens preparadas para envio.",
        "data": created_messages,
        "total": len(created_messages)
    }), 201

@send_messages_bp.route("/send-messages", methods=["GET"])
def list_sent_messages():

    if len(send_messages):

        return jsonify({
            "success": True,
            "data": send_messages,
            "total": len(send_messages)
        }), 200

    return {"error": "Mensagens enviadas não encontradas."}, 404