# chat/admin.py
from django.contrib import admin
from .models import Message  # This line correctly imports the model from models.py

admin.site.register(Message) # This line registers the imported model