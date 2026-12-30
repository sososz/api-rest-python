def validate_templates(data):

    errors = []

    if not data:
        return [{"error": "É necessário enviar os dados dos templates."}], 400
    
    if "name" not in data or str(data["name"]).strip() == "":
        errors.append({"error": "É necessário fornecer um nome para o template."})
    else:
        data["name"] = str(data["name"]).strip()
        
    if "text" not in data or str(data["text"]).strip() == "":
        errors.append({"error": "É necessário fornecer um texto para o template."})
    else:
        data["text"] = str(data["text"]).strip()

        if len(data["text"]) < 20:
            errors.append({
                "error": "O texto do template precisa ter no mínimo 20 caracteres."
            })

    if errors:
        return errors, 400
    
    return None