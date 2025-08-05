# communities/models.py
from django.db import models
from django.conf import settings # Import settings to get AUTH_USER_MODEL

class Community(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    # You might want to add a 'creator' field linking to CustomUser

    def __str__(self):
        return self.name

class Thread(models.Model):
    community = models.ForeignKey(Community, on_delete=models.CASCADE, related_name='threads')
    title = models.CharField(max_length=255)
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_threads')
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Post(models.Model):
    thread = models.ForeignKey(Thread, on_delete=models.CASCADE, related_name='posts')
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at'] # Order posts within a thread

    def __str__(self):
        return f"Post by {self.creator.username} in {self.thread.title}"