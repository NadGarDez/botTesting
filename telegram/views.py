from django.shortcuts import render, HttpResponse
from django.conf import settings

token = settings.TELEGRAM_BOT_TOKEN

print(token)
# Create your views here.

def telegram_webhook(request):
    
    if request.method == 'POST':
        update_data = request.POST.get('update')
        print(update_data)
        
        if 'message' in update_data:
            print(update_data['message'])
            
            chat_id = update_data['message']['chat_id']
            text = update_data['message']['text']
            print(f"Chat ID: {chat_id}, Text: {text}")
            
            
    
    return HttpResponse("Telegram Webhook")