from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def whatsapp_webhook(request):
    """
    Webhook handler for Meta WhatsApp Cloud API.
    Handles verification (GET) and incoming status updates (POST).
    """
    if request.method == 'GET':
        mode = request.GET.get('hub.mode')
        token = request.GET.get('hub.verify_token')
        challenge = request.GET.get('hub.challenge')
        
        # Verify Token (mock check)
        if mode == 'subscribe' and token == 'smart_local_platform_wa_token':
            return HttpResponse(challenge, status=200)
        return HttpResponse('Verification token mismatch', status=403)
        
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            # Process webhook events here (messages, statuses)
            # For brevity: we acknowledge receipt
            return HttpResponse('EVENT_RECEIVED', status=200)
        except json.JSONDecodeError:
            return HttpResponse('Invalid JSON', status=400)
            
    return HttpResponse('Method not allowed', status=405)
