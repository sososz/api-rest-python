from flask import Blueprint, request, jsonify
from validations.students_validator import validate_student
from validations.update_validator import validate_update
from repositories.student_repository import (
    get_all_students,
    get_student_by_id,
    create_student,
    update_student,
    delete_student
)

students_bp = Blueprint("students", __name__)


@students_bp.route("/students", methods=["GET"])
def list_students():
    students = get_all_students()

    return jsonify({"students": students})


@students_bp.route("/students/<int:id>", methods=["GET"])
def return_student(id):
    student = get_student_by_id(id)

    if not student: 
        return {"error": "Aluno não encontrado."}, 404

    return jsonify(student)


@students_bp.route("/students", methods=["POST"])
def save_students():
    data = request.get_json()

    error = validate_student(data)
     
    if error: 
        return error

    student = create_student(data)

    return jsonify(student), 201


@students_bp.route("/students/<int:id>", methods=["PUT"])
def change_student(id):
    data = request.get_json()

    error = validate_student(data)

    update_error = validate_update(id)
    
    if error: 
        return error

    if update_error:
        return update_error

    student = update_student(id, data)

    if not student:
        return {"error": "Aluno não encontrado."}, 404

    return jsonify(student), 200


@students_bp.route("/students/<int:id>", methods=["DELETE"])
def exclude_student(id):
    deleted = delete_student(id)

    if not deleted:
        return {"error": "Aluno não encontrado."}, 404

    return {
        "message": "Aluno excluído com sucesso."
    }
