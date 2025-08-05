# chat/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Message
from users.models import CustomUser # Import CustomUser to get user details
from .forms import MessageForm # We'll create this form
from notifications.models import Notification


@login_required
def inbox(request):
    # Get unique users with whom the current user has exchanged messages
    messages_sent = Message.objects.filter(sender=request.user).values_list('receiver', flat=True)
    messages_received = Message.objects.filter(receiver=request.user).values_list('sender', flat=True)
    
    # Combine and get unique user IDs
    interacted_user_ids = list(set(list(messages_sent) + list(messages_received)))
    
    # Filter out the current user's own ID
    if request.user.id in interacted_user_ids:
        interacted_user_ids.remove(request.user.id)

    interacted_users = CustomUser.objects.filter(id__in=interacted_user_ids)
    
    # For each user, get the last message (either sent or received)
    conversations = []
    for user in interacted_users:
        last_message = Message.objects.filter(
            Q(sender=request.user, receiver=user) | Q(sender=user, receiver=request.user)
        ).order_by('-timestamp').first()
        if last_message:
            conversations.append({'user': user, 'last_message': last_message})

    # Sort conversations by last message timestamp
    conversations.sort(key=lambda x: x['last_message'].timestamp, reverse=True)

    return render(request, 'chat/inbox.html', {'conversations': conversations})

@login_required
def conversation(request, user_id):
    other_user = get_object_or_404(CustomUser, pk=user_id)
    # Get all messages between current user and other_user
    messages = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) | Q(sender=other_user, receiver=request.user)
    ).order_by('timestamp')

    # Mark messages received by current user as read
    Message.objects.filter(receiver=request.user, sender=other_user, is_read=False).update(is_read=True)

    form = MessageForm() # For sending new messages
    return render(request, 'chat/conversation.html', {'other_user': other_user, 'messages': messages, 'form': form})

# chat/views.py
# ... other views ...

@login_required
def send_message(request, receiver_id):
    if request.method == 'POST':
        receiver = get_object_or_404(CustomUser, pk=receiver_id)
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = receiver
            message.save()

            # Create a notification for the recipient
            Notification.objects.create(
                user=receiver,
                message=f"You have a new message from {request.user.name or request.user.username}",
                link="/chat/inbox/"
            )

            return redirect('chat:conversation', user_id=receiver_id)
    return redirect('chat:inbox')