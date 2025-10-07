from django.shortcuts import render, HttpResponse 
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import requests
import json
from django.http import JsonResponse


token = settings.TELEGRAM_BOT_TOKEN

print(token)

@csrf_exempt
def telegram_webhook(request):
    if request.method != 'POST':
        return HttpResponse("Webhook endpoint is active.", status=200)

    try:
        update_data = json.loads(request.body)
        print(f"Datos recibidos: {update_data}")

        if 'message' in update_data:
            message = update_data.get('message', {})
            chat_id = message.get('chat', {}).get('id')
            text = message.get('text')
            
            if chat_id and text:
                print(f"Chat ID: {chat_id}, Texto: {text}")

                url = f"https://api.telegram.org/bot{token}/sendMessage"
                
                respuesta_bot = f"Recibí tu mensaje: '{text}'. ¡Gracias por contactarnos!"
                
                payload = {
                    "chat_id": chat_id,
                    "text": respuesta_bot 
                }
                
                response = requests.post(url, json=payload)
                print(f"Respuesta de la API de Telegram: {response.status_code}")
                
        return JsonResponse({"status": "ok"})

    except json.JSONDecodeError:
        print("Error: El cuerpo de la petición no es JSON válido.")
        return HttpResponse('Invalid JSON', status=400)
    
    except Exception as e:
        print(f"Error inesperado al procesar webhook: {e}")
        return HttpResponse('Internal Server Error', status=500)