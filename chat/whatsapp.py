from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from twilio.twiml.messaging_response import MessagingResponse
from .models import Conversation
import uuid

@csrf_exempt
def whatsapp_bot(request):
    msg = request.POST.get('Body')
    sender = request.POST.get('From')

    if not msg:
        return HttpResponse("No message received")

    session_id = sender  # use phone number as session

    # Save user message
    Conversation.objects.create(
        session_id=session_id,
        role="user",
        message=msg
    )

    text = msg.lower()

    # 🤖 BOT LOGIC (same as your web bot)
    if "hello" in text:
        reply = "Hello 👋 Welcome to our support team."
    elif "late" in text:
        reply = "Sorry for the delay. Please wait 24–48 hours."
    elif "refund" in text:
        reply = "Your refund request is being processed."
    elif "order" in text:
        reply = "Please send your order ID."
    else:
        reply = f"We received: '{msg}'. Our team will respond soon."

    # Save bot reply
    Conversation.objects.create(
        session_id=session_id,
        role="bot",
        message=reply
    )

    # Respond to WhatsApp
    response = MessagingResponse()
    response.message(reply)

    return HttpResponse(str(response))