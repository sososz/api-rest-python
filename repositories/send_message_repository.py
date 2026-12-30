from database.connection import get_connection


def normalize_sentmessage(message):
    if not message:
        return None

    wasasucced = message.get("wasasucced")

    if isinstance(wasasucced, (bytes, bytearray)):
        wasasucced = wasasucced != b"\x00"
    else:
        wasasucced = bool(wasasucced)

    return {
        "id": message["id"],
        "studentid": message["studentid"],
        "templatemessageid": message["templatemessageid"],
        "datecreated": message["datecreated"],
        "wasasucced": wasasucced
    }

def create_sentmessage(message):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        INSERT INTO base_sendmessage (
            studentid,
            templatemessageid,
            wasasucced,
            datecreated
        )
        VALUES (%s, %s, %s, %s)
    """, (
        message["studentid"],
        message["templatemessageid"],
        1 if message["wasasucced"] else 0,
        message.get("datecreated")
    ))

    connection.commit()

    new_id = cursor.lastrowid

    cursor.close()
    connection.close()

    affected_rows = cursor.rowcount

    return get_sentmessage_by_id(new_id)

def get_sentmessage_by_id(message_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            studentid,
            templatemessageid,
            datecreated,
            wasasucced
        FROM base_sendmessage
        WHERE id = %s
    """, (message_id,))

    message = cursor.fetchone()
    cursor.close()
    connection.close()

    return normalize_sentmessage(message)

def get_all_sentmessages():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            id,
            studentid,
            templatemessageid,
            datecreated,
            wasasucced
        FROM base_sendmessage
        ORDER BY id DESC
    """)

    messages = cursor.fetchall()

    cursor.close()
    connection.close()

    return [normalize_sentmessage(message) for message in messages]