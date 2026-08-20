from flask import Blueprint, request, jsonify
from validations.templates_validator import validate_templates

templates_bp = Blueprint("templates", __name__)

templates = [
    {
        "id": 1,
        "name": "Cobrança de mensalidade",
        "message": "Olá, {{studentName}}! Sua mensalidade de R$ {{monthlyFee}} vence no dia {{dueDate}} desse mês."
    },
    {
        "id": 2,
        "name": "Boas-vindas",
        "message": "Olá, {{studentName}}! Seja bem-vindo(a)."
    },
    {
        "id": 3,
        "name": "Lembrete de pagamento",
        "message": "Olá, {{studentName}}! Minha api ta funcionando, obrigada. Inclusive quem mandou isso não foi eu kkkkk"
    }
]


@templates_bp.route("/templates", methods=["GET"])
def list_templates():
    return jsonify({
        "success": True,
        "data": templates,
        "total": len(templates)
    }), 200

@templates_bp.route("/templates/<int:id>", methods=["GET"])
def return_templates(id):
    for template in templates:
        if template["id"] == id:
            return template

    return {"error": "Template não encontrado."}, 404

@templates_bp.route("/templates", methods=["POST"])
def save_templates():
    data = request.get_json()

    error = validate_templates(data)

    if error: 
        return error
    
    new_template = {
        "id": len(templates) + 1,
        "name": data["name"],
        "message": data["message"]
    }

    templates.append(new_template)

    return new_template, 201

@templates_bp.route("/templates/<int:id>", methods=["PUT"])
def update_template(id):
    data = request.get_json()

    error = validate_templates(data)
    
    if error: 
        return error

    for template in templates:
        if template["id"] == id:
            template["name"] = data["name"]
            template["message"] = data["message"]
            return template

    return {"error": "Template não encontrado"}, 404

@templates_bp.route("/templates/<int:id>", methods=["DELETE"])
def exclude_template(id):
    for template in templates:
        if template["id"] == id:
            templates.remove(template)
            return {"message": "Template excluído com sucesso."}

    return {"error": "Template não encontrado"}, 404

