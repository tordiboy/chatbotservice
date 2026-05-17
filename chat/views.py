import json
import uuid
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Conversation

def index(request):
    return render(request, "index.html")


@csrf_exempt
def chat_view(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_message = data.get("message")
        session_id = data.get("session_id")

        if not session_id:
            session_id = str(uuid.uuid4())

        # Save user message
        Conversation.objects.create(
            session_id=session_id,
            role="user",
            message=user_message
        )

        # 🔥 SMART FAKE AI LOGIC
        text = user_message.lower()

        if "late" in text or "delay" in text:
            bot_reply = "We’re sorry for the delay. Please allow 24–48 hours for an update."
        elif "refund" in text:
            bot_reply = "Your refund request has been received and is being processed."
        elif "order" in text:
            bot_reply = "Please provide your order ID so we can assist you better."
        elif "hello" in text or "hi" in text:
            bot_reply = "Hello 👋 How can I help you today?"
        elif "angry" in text or "bad" in text:
            bot_reply = "We understand your frustration. Our support team will resolve this quickly."
        else:
            bot_reply = f"Thanks for your message: '{user_message}'. Our team will respond shortly."

        # Save bot message
        Conversation.objects.create(
            session_id=session_id,
            role="bot",
            message=bot_reply
        )

        return JsonResponse({
            "reply": bot_reply,
            "session_id": session_id
        })

    return JsonResponse({"error": "Invalid request"})