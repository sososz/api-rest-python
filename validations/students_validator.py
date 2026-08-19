def validate_student(data):

    errors = []

    if not data:
        return [{"error": "É necessário enviar os dados do estudante."}], 400
    
    if "name" not in data:
        errors.append({"error": "É necessário preencher o campo nome."})

    else:
        data["name"] = data["name"].strip()

        if data["name"] == "":
            errors.append({"error": "É necessário preencher o campo nome."})
        
    if "phonenumber" not in data:
        errors.append({"error": "É necessário preencher o campo telefone."})

    else:
        data["phonenumber"] = data["phonenumber"].strip()

        if data["phonenumber"] == "":
            errors.append({"error": "É necessário preencher o campo telefone."})
       

    if "datestart" not in data:
        errors.append({"error": "É necessário preencher o campo data de início."})

    else:
        data["datestart"] = data["datestart"].strip()

        if data["datestart"] == "":
            errors.append({"error": "É necessário preencher o campo data de início."})

    if "monthlyfee" not in data or data["monthlyfee"] is None:
        errors.append({"error": "É necessário preencher o campo mensalidade."})

    if errors:
        return errors, 400
    
    else:
        return None