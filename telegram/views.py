from django.shortcuts import render, HttpResponse

# Create your views here.

def telegram_webhook(request):
    return HttpResponse("Telegram Webhook")