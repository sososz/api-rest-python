def validate_update(id):

    if not id or id == 0:
        return [{"error": "É necessário enviar um Id para atualização."}], 400

    return None