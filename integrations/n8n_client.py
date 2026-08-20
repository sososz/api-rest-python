import os
import requests


def send_whatsapp_message(telephone, message):
    n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL", "").strip()

    payload = {
        "telephone": telephone,
        "message": message
    }

    if not n8n_webhook_url:
        return {
            "success": False,
            "mocked": True,
            "message": "N8N_WEBHOOK_URL não configurada no .env.",
            "payload": payload
        }

    try:
        response = requests.post(
            n8n_webhook_url,
            json=payload,
            timeout=15
        )

        response.raise_for_status()

        try:
            response_data = response.json()
        except ValueError:
            response_data = response.text

        return {
            "success": True,
            "statusCode": response.status_code,
            "response": response_data,
            "payload": payload
        }

    except requests.RequestException as error:
        return {
            "success": False,
            "message": "Erro ao chamar webhook do n8n.",
            "error": str(error),
            "payload": payload
        }