from flask import Blueprint, request, jsonify
from validations.templates_validator import validate_templates
from validations.update_validator import validate_update
from repositories.template_repository import (
    get_all_templates,
    get_template_by_id,
    create_template,
    edit_template,
    delete_template
)

templates_bp = Blueprint("templates", __name__)


@templates_bp.route("/templates", methods=["GET"])
def list_templates():

    templates = get_all_templates()

    return jsonify({"templates": templates})

@templates_bp.route("/templates/<int:id>", methods=["GET"])
def return_templates(id):
    template = get_template_by_id(id)

    if not template:
        return {"error": "Template não encontrado."}, 404

    return jsonify(template)

@templates_bp.route("/templates", methods=["POST"])
def save_templates():
    data = request.get_json()

    error = validate_templates(data)

    if error: 
        return error
    
    template = create_template(data)

    return jsonify(template), 201

@templates_bp.route("/templates/<int:id>", methods=["PUT"])
def update_template(id):
    data = request.get_json()

    error = validate_templates(data)

    update_error = validate_update(id)
    
    if error: 
        return error

    if update_error:
        return update_error

    template = edit_template(id, data)

    if not template:
        return {"error": "Template não encontrado"}, 404

    return jsonify(template), 200

@templates_bp.route("/templates/<int:id>", methods=["DELETE"])
def exclude_template(id):
    deleted = delete_template(id)

    if not deleted:
        return {"error": "Template não encontrado"}, 404

    return jsonify({"message": "Template excluído com sucesso"}), 200


