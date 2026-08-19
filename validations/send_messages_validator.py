def validate_sent_messages(data):

    errors = []

    if not data:
        return [{"error": "É necessário enviar os dados das mensagens encaminhadas."}], 400
    
    if "templateId" not in data or data["templateId"] is None:
        errors.append({"error": "É necessário selecionar o template da mensagem."})
        
    if "studentsIds" not in data or data["studentsIds"] is None or len(data["studentsIds"]) == 0:
        errors.append({"error": "É necessário selecionar ao menos um aluno."})

    if errors:
        return errors, 400
    
    else:
        return None