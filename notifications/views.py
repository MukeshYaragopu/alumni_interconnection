# notifications/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list(request):
    user_notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    # Mark all notifications as read when the user views them
    user_notifications.update(is_read=True)
    return render(request, 'notifications/notification_list.html', {'notifications': user_notifications})

@login_required
def clear_notifications(request):
    # Delete all notifications for the current user
    Notification.objects.filter(user=request.user).delete()
    return redirect('notifications:list')