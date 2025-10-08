from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
import json
import os
from datetime import datetime

VERIFY_TOKEN = '1234'
@csrf_exempt
def whatsapp_webhook(request):
    
    if request.method == 'GET':
        
        mode = request.GET.get('hub.mode')
        challenge = request.GET.get('hub.challenge')
        token = request.GET.get('hub.verify_token')

        if mode == 'subscribe' and token == VERIFY_TOKEN:
            print('WEBHOOK DE WHATSAPP VERIFICADO')
            return HttpResponse(challenge, status=200)
        
        else:
            return HttpResponse('Verificación fallida: Token incorrecto o modo no soportado.', status=403)

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\n\nWebhook de WhatsApp recibido {timestamp}\n")
            print(json.dumps(data, indent=2))
            
            # Aquí iría la lógica para procesar el mensaje y responder.

            return HttpResponse('EVENT_RECEIVED', status=200)
            
        except json.JSONDecodeError:
            return HttpResponse('Invalid JSON', status=400)
        
        except Exception as e:
            print(f"Error inesperado al procesar webhook: {e}")
            return HttpResponse('Internal Server Error', status=500)

    return HttpResponse('Método no permitido', status=405)