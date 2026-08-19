from flask import Blueprint, jsonify

templates_bp = Blueprint("templates", __name__)

templates = [
    {
        "id": 1,
        "code": "cobranca_mensalidade",
        "name": "Cobrança de mensalidade",
        "message": "Olá, {{studentName}}! Sua mensalidade de R$ {{monthlyFee}} vence em {{dueDate}}."
    },
    {
        "id": 2,
        "code": "boas_vindas",
        "name": "Boas-vindas",
        "message": "Olá, {{studentName}}! Seja bem-vindo(a)."
    },
    {
        "id": 3,
        "code": "lembrete_pagamento",
        "name": "Lembrete de pagamento",
        "message": "Olá, {{studentName}}! Passando para lembrar sobre sua mensalidade."
    }
]


@templates_bp.route("/templates", methods=["GET"])
def list_templates():
    return jsonify({
        "success": True,
        "data": templates,
        "total": len(templates)
    }), 200