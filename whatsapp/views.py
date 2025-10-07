from django.shortcuts import render, HttpResponse

# Create your views here.

def whatsapp_webhook(request):
    return HttpResponse("WhatsApp Webhook")