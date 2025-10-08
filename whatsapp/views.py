from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
import json
import os
from datetime import datetime
from .utils import send_whatsapp_text_message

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
            entry = data.get('entry', [{}])[0]
            changes = entry.get('changes', [{}])[0]
            value = changes.get('value', {})
            
            if 'messages' in value:
                
                message = value['messages'][0]
                recipient_id = message.get('from') # El número al que responderemos
                message_type = message.get('type')
                
                # Procesar solo mensajes de tipo 'text'
                if message_type == 'text':
                    received_text = message['text']['body']
                    print(f"Mensaje recibido de {recipient_id}: {received_text}")

                    respuesta = f"¡Hola, soy tu bot! Recibí tu mensaje: '{received_text}'."

                    # 3. Enviar la respuesta
                    send_whatsapp_text_message(
                        recipient_number=recipient_id,
                        message_text=respuesta
                    )
                    
            # === Fin de la Lógica ===

            return HttpResponse('EVENT_RECEIVED', status=200)
            
        except json.JSONDecodeError:
            return HttpResponse('Invalid JSON', status=400)
        
        except Exception as e:
            print(f"Error inesperado al procesar webhook: {e}")
            return HttpResponse('Internal Server Error', status=500)

    return HttpResponse('Método no permitido', status=405)