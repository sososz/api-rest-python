from database.connection import get_connection


def normalize_student(student):
    if not student:
        return None

    waspaid = student.get("waspaid")

    if isinstance(waspaid, (bytes, bytearray)):
        waspaid = waspaid != b"\x00"
    else:
        waspaid = bool(waspaid)

    return {
        "id": student["id"],
        "name": student["name"],
        "phonenumber": student["phonenumber"],
        "datestart": str(student["datestart"]) if student["datestart"] else None,
        "waspaid": waspaid,
        "monthlyfee": float(student["monthlyfee"]) if student["monthlyfee"] is not None else None
    }


def list_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            phonenumber,
            datestart,
            waspaid,
            monthlyfee
        FROM base_student
        ORDER BY id DESC
    """)

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return [normalize_student(student) for student in students]

def get_student_by_id(student_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            phonenumber,
            datestart,
            waspaid,
            monthlyfee
        FROM base_student
        WHERE id = %s
    """, (student_id,))

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    return normalize_student(student)


def create_student(data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""ggrrgr
        INSERT INTO base_student (
            name,
            phonenumber,
            datestart,
            waspaid,
            monthlyfee
        )
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data["name"],
        data["phonenumber"],
        data.get("datestart"),
        1 if data["waspaid"] else 0,
        data.get("monthlyfee")
    ))

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return get_student_by_id(new_id)


def update_student(student_id, data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        UPDATE base_student
        SET
            name = %s,
            phonenumber = %s,
            datestart = %s,
            waspaid = %s,
            monthlyfee = %s
        WHERE id = %s
    """, (
        data["name"],
        data["phonenumber"],
        data.get("datestart"),
        1 if data["waspaid"] else 0,
        data.get("monthlyfee"),
        student_id
    ))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if affected_rows == 0:
        return None

    return get_student_by_id(student_id)


def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        DELETE FROM base_student
        WHERE id = %s
    """, (student_id,))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    return affected_rows > 0