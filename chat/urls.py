# chat/urls.py
from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('inbox/', views.inbox, name='inbox'),
    path('<int:user_id>/', views.conversation, name='conversation'), # User ID for 1-to-1 chat
    path('send_message/<int:receiver_id>/', views.send_message, name='send_message'),
]