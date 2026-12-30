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

        if len(data["phonenumber"]) < 10:
            errors.append({"error": "É necessário preencher o campo telefone completo. Exemplo: (21) 91234-5678 ou (21) 1234-5678"})
       

    if "datestart" not in data or data["datestart"] is None:
        errors.append({"error": "É necessário preencher o campo data de início."})

    else:
        data["datestart"] = data["datestart"].strip()

        if data["datestart"] == "":
            errors.append({"error": "É necessário preencher o campo data de início."})

    if "datedue" not in data or data["datedue"] is None or data["datedue"] == 0:
        errors.append({"error": "É necessário preencher o campo data de vencimento."})

    if "monthlyfee" not in data or data["monthlyfee"] is None or data["monthlyfee"] == 0:
        errors.append({"error": "É necessário preencher o campo mensalidade."})

    if errors:
        return errors, 400
    
    else:
        return None