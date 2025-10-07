from django.shortcuts import render, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import requests


token = settings.TELEGRAM_BOT_TOKEN

print(token)
# Create your views here.
@csrf_exempt
def telegram_webhook(request):
    
    if request.method == 'POST':
        update_data = request.POST.get('update')
        print(update_data)
        
        if 'message' in update_data:
            print(update_data['message'])
            
            chat_id = update_data['message']['chat_id']
            text = update_data['message']['text']
            print(f"Chat ID: {chat_id}, Text: {text}")
            
            url = f"https://api.telegram.org/bot{token}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": text
            }
            headers = {
                "Content-Type": "application/json"
            }
            response = requests.post(url, json=payload, headers=headers)
            print(f"Telegram API response: {response.status_code}, {response.text}")
            return
            
    else:
        return HttpResponse("Hello, this is the Telegram webhook endpoint.")   
    