from django.urls import path
from .views import index, chat_view
from .whatsapp import whatsapp_bot

urlpatterns = [
    path("", index),
    path("chat/", chat_view),
    path("whatsapp/", whatsapp_bot),
]