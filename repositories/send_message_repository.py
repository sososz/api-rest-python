from database.connection import get_connection


def normalize_message(message):
    if not message:
        return None

     wasasucced = message.get("wasasucced")

    if isinstance(wasasucced, (bytes, bytearray)):
        wasasucced = wasasucced != b"\x00"
    else:
        wasasucced = bool(wasasucced) wasasucced = message.get("wasasucced")

    if isinstance(wasasucced, (bytes, bytearray)):
        wasasucced = wasasucced != b"\x00"
    else:
        wasasucced = bool(wasasucced)

    return {
        "id": message["id"],
        "studentid": message["studentid"],
        "templatemessageid": message["templatemessageid"],
        "name": message["name"],
        "text": message["text"]
    }


def list_templates():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            text
        FROM base_messagetemplate
        ORDER BY id DESC
    """)

    templates = cursor.fetchall()

    cursor.close()
    connection.close()

    return [normalize_template(template) for template in templates]


def get_template_by_id(template_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            text
        FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    template = cursor.fetchone()

    cursor.close()
    connection.close()

    return normalize_template(template)("""
            id,
            name,
            text
        FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    template = cursor.fetchone()

    cursor.close()
    connection.close()

    return normalize_template(template)



def create_template(data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        INSERT INTO base_messagetemplate (
            name,
            text
        )
        VALUES (%s, %s)
    """, (
        data["name"],
        data["text"]
    ))

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return get_template_by_id(new_id)


def update_template(template_id, data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        UPDATE base_messagetemplate
        SET
            name = %s,
            text = %s
        WHERE id = %s
    """, (
        data["name"],
        data["text"],
        template_id
    ))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if affected_rows == 0:
        return None

    return get_template_by_id(template_id)


def delete_template(template_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        DELETE FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    return affected_rows > 0
from database.connection import get_connection


def normalize_template(template):
    if not template:
        return None

    return {
        "id": template["id"],
        "name": template["name"],
        "text": template["text"]
    }


def list_templates():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            text
        FROM base_messagetemplate
        ORDER BY id DESC
    """)

    templates = cursor.fetchall()

    cursor.close()
    connection.close()

    return [normalize_template(template) for template in templates]


def get_template_by_id(template_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            name,
            text
        FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    template = cursor.fetchone()

    cursor.close()
    connection.close()

    return normalize_template(template)("""
            id,
            name,
            text
        FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    template = cursor.fetchone()

    cursor.close()
    connection.close()

    return normalize_template(template)



def create_template(data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        INSERT INTO base_messagetemplate (
            name,
            text
        )
        VALUES (%s, %s)
    """, (
        data["name"],
        data["text"]
    ))

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    return get_template_by_id(new_id)


def update_template(template_id, data):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        UPDATE base_messagetemplate
        SET
            name = %s,
            text = %s
        WHERE id = %s
    """, (
        data["name"],
        data["text"],
        template_id
    ))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if affected_rows == 0:
        return None

    return get_template_by_id(template_id)


def delete_template(template_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        DELETE FROM base_messagetemplate
        WHERE id = %s
    """, (template_id,))

    connection.commit()

    affected_rows = cursor.rowcount

    cursor.close()
    connection.close()

    return affected_rows > 0
v