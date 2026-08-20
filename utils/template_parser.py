def parse_template_message(template_message, student):
    message = template_message

    message = message.replace("{{studentName}}", student["name"])
    message = message.replace("{{monthlyFee}}", str(student["monthlyfee"]).replace(".", ","))

    due_date = student.get("dueDate")

    if due_date is not None:
        message = message.replace("{{dueDate}}", str(due_date))
    else:
        message = message.replace("{{dueDate}}", "")
  
    return message