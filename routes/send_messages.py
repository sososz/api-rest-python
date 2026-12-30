from flask import Blueprint, request, jsonify
from datetime import datetime
from validations.send_messages_validator import validate_send_messages
from integrations.n8n_client import send_whatsapp_message
from repositories.template_repository import get_template_by_id
from repositories.student_repository import get_student_by_id
from utils.template_parser import parse_template_message
from repositories.send_message_repository import (
    get_all_sentmessages,
    create_sentmessage
)

send_messages_bp = Blueprint("send_messages", __name__)

@send_messages_bp.route("/send-message/bulk", methods=["POST"])
def send_message_to_students():
    data = request.get_json() or {}

    error = validate_send_messages(data)

    if error:
        return error

    students_ids = data.get("studentsIds", [])

    created_messages = []

    template_id = data["templateId"]

    template = get_template_by_id(template_id)

    if not template:
        return jsonify({
            "success": False,
            "message": "Template não encontrado."
        }), 404


    for student_id in students_ids:
        student = get_student_by_id(student_id)

        if not student:
            continue

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        telephone = "55" + student["phonenumber"]
        message = parse_template_message(template["text"], student)

        n8n_response = send_whatsapp_message(telephone, message)

        status = "sent" if n8n_response["success"] else "error"

        sent_message = {
            "studentid": student["id"],
            "templatemessageid": template["id"],
            "wasasucced": n8n_response["success"],
            "datecreated": created_at
        }

        created_sentmessage = create_sentmessage(sent_message)

        send_message = {
            "id": created_sentmessage["id"],
            "studentId": student["id"],
            "templateId": template["id"],
            "dateCreated": created_at,
            "status": status,
            "n8nResponse": n8n_response
        }

        created_messages.append(send_message)

    
    return jsonify({
        "success": True,
        "message": "Mensagens preparadas para envio.",
        "data": created_messages,
        "total": len(created_messages)
    }), 201

@send_messages_bp.route("/sent-messages", methods=["GET"])
def list_sent_messages():

    sent_messages = get_all_sentmessages()

    if sent_messages:
        return jsonify({"sent_messages": sent_messages})

    return {"error": "Mensagens enviadas não encontradas."}, 404