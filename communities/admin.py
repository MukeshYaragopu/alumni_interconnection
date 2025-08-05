# communities/admin.py
from django.contrib import admin
from .models import Community, Thread, Post

admin.site.register(Community)
admin.site.register(Thread)
admin.site.register(Post)