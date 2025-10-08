import requests
import os
import json
from django.http import HttpResponse

WHATSAPP_ACCESS_TOKEN = os.environ.get('WHATSAPP_ACCESS_TOKEN')
WHATSAPP_PHONE_ID = os.environ.get('WHATSAPP_PHONE_ID')
API_VERSION = "v22.0" 

def send_whatsapp_text_message(recipient_number: str, message_text: str):
    """
    Envía un mensaje de texto libre (Sesión) de WhatsApp.
    Solo debe usarse si el usuario ha contactado en las últimas 24h.
    """
    if not WHATSAPP_ACCESS_TOKEN or not WHATSAPP_PHONE_ID:
        return {"status": "error", "message": "Credenciales de API faltantes."}

    url = (
        f"https://graph.facebook.com/{API_VERSION}/"
        f"{WHATSAPP_PHONE_ID}/messages"
    )

    # El payload para texto libre (plain text)
    payload = {
        "messaging_product": "whatsapp",
        "to": recipient_number,
        "type": "text",
        "text": {
            "body": message_text # Aquí va tu texto plano
        }
    }

    headers = {
        "Authorization": f"Bearer {WHATSAPP_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response_data = response.json()
        
        if response.status_code == 200:
            return {"status": "success", "data": response_data}
        else:
            print(f"ERROR API: {response.status_code} - {response.text}")
            return {"status": "error", "message": "Fallo al enviar texto libre.", "details": response_data}

    except requests.exceptions.RequestException as e:
        return {"status": "error", "message": f"Error de conexión: {e}"}
    