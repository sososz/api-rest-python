import os
import requests


def send_whatsapp_message(telephone, message):
    n8n_webhook_url = os.getenv("N8N_WEBHOOK_URL")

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

    response = requests.get(
        n8n_webhook_url,
        params=payload,
        timeout=15
    )

    response.raise_for_status()

    return {
        "success": True,
        "statusCode": response.status_code,
        "response": response.text
    }