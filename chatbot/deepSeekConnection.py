# mi_app/ai_connector.py

from openai import OpenAI
import os
import sys
from django.conf import settings 

try:
    api_key = os.environ.get('DEEPSEEK_API_KEY')
    base_url = "https://api.deepseek.com"

    if not api_key:
        print("🔴 ADVERTENCIA: La clave DEEPSEEK_API_KEY no está configurada.", file=sys.stderr)
        ai_client = None
    else:
        ai_client = OpenAI(api_key=api_key, base_url=base_url)
        print("✅ Cliente de IA (DeepSeek) inicializado globalmente.")

except Exception as e:
    print(f"❌ ERROR FATAL al inicializar el cliente de IA: {e}", file=sys.stderr)
    ai_client = None
