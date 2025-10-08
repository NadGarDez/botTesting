from django.urls import path
from .views import whatsapp_webhook, deepseekTestConnetion

urlpatterns = [
    path('webhook/', whatsapp_webhook, name='whatsapp_webhook'),
    path('test-connection/', deepseekTestConnetion, name='deepseek_test_connection'),
]
