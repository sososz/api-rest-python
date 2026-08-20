def validate_templates(data):

    errors = []

    if not data:
        return [{"error": "É necessário enviar os dados dos templates."}], 400
    
    if "name" not in data or str(data["name"]).strip() == "":
        errors.append({"error": "É necessário fornecer um nome para o template."})
    else:
        data["name"] = str(data["name"]).strip()
        
    if "message" not in data or str(data["message"]).strip() == "":
        errors.append({"error": "É necessário fornecer uma mensagem."})
    else:
        data["message"] = str(data["message"]).strip()

        if len(data["message"]) < 20:
            errors.append({
                "error": "A mensagem precisa ter no mínimo 20 caracteres."
            })

    if errors:
        return errors, 400
    
    return None