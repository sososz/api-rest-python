from flask import Blueprint, request, jsonify
from validations.students_validator import validate_student

students_bp = Blueprint("students", __name__)

students = [
    {
        "id": 1,
        "name": "Maria",
        "phonenumber": "21988300434",
        "datestart": "2026-08-14 16:56:46",
        "waspaid": True,
        "monthlyfee": 300,
        "dueDate": 10
    },
    {
        "id": 2,
        "name": "João",
        "phonenumber": "21988300344",
        "datestart": "2026-08-14 16:56:46",
        "waspaid": True,
        "monthlyfee": 200,
        "dueDate": None
    },
    {
        "id": 3,
        "name": "Paulo",
        "phonenumber": "21973773451",
        "datestart": "2026-08-14 16:56:46",
        "waspaid": True,
        "monthlyfee": 300,
        "dueDate": 25
    },
    {
        "id": 4,
        "name": "Marcos",
        "phonenumber": "21988309344",
        "datestart": "2026-08-14 16:56:46",
        "waspaid": False,
        "monthlyfee": 400,
        "dueDate": 20
    },
    {
        "id": 5,
        "name": "Lívia",
        "phonenumber": "21971635318",
        "datestart": "2026-08-14 16:56:46",
        "waspaid": True,
        "monthlyfee": 300,
        "dueDate": 10
    },
]

@students_bp.route("/students", methods=["GET"])
def list_students():
    return jsonify({"students": students})


@students_bp.route("/students/<int:id>", methods=["GET"])
def return_student(id):
    for student in students:
        if student["id"] == id:
            return student

    return {"error": "Aluno não encontrado."}, 404


@students_bp.route("/students", methods=["POST"])
def save_students():
    data = request.get_json()

    error = validate_student(data)

    if error: 
        return error
    
    new_student = {
        "id": len(students) + 1,
        "name": data["name"],
        "phonenumber": data["phonenumber"],
        "datestart": data["datestart"],
        "waspaid": data["waspaid"],
        "monthlyfee": data["monthlyfee"],
        "dueDate": data["dueDate"],
    }

    students.append(new_student)

    return new_student, 201


@students_bp.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    data = request.get_json()

    error = validate_student(data)
    
    if error: 
        return error

    for student in students:
        if student["id"] == id:
            student["name"] = data["name"]
            student["phonenumber"] = data["phonenumber"]
            student["datestart"] = data["datestart"]
            student["waspaid"] = data["waspaid"]
            student["monthlyfee"] = data["monthlyfee"]
            student["dueDate"] = data["dueDate"]
            return student

    return {"error": "Aluno não encontrado"}, 404


@students_bp.route("/students/<int:id>", methods=["DELETE"])
def exclude_student(id):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return {"message": "Aluno excluído com sucesso."}

    return {"error": "Aluno não encontrado"}, 404
