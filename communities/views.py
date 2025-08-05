# communities/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Community, Thread, Post
from .forms import CommunityForm, ThreadForm, PostForm # We'll create these forms
from notifications.models import Notification # New import
from users.models import CustomUser # New import

@login_required
def community_list(request):
    communities = Community.objects.all()
    return render(request, 'communities/community_list.html', {'communities': communities})

@login_required
def community_detail(request, pk):
    community = get_object_or_404(Community, pk=pk)
    threads = community.threads.all().order_by('-last_activity')
    return render(request, 'communities/community_detail.html', {'community': community, 'threads': threads})


@login_required
def create_thread(request, community_pk):
    community = get_object_or_404(Community, pk=community_pk)
    if request.method == 'POST':
        form = ThreadForm(request.POST)
        if form.is_valid():
            thread = form.save(commit=False)
            thread.community = community
            thread.creator = request.user
            thread.save()

            # Create notifications for all users
            all_users = CustomUser.objects.all()
            for user in all_users:
                Notification.objects.create(
                    user=user,
                    message=f"A new thread has been created in '{community.name}': {thread.title}",
                    link=f"/communities/thread/{thread.pk}/"
                )

            return redirect('communities:thread_detail', pk=thread.pk)
    else:
        form = ThreadForm()
    return render(request, 'communities/create_thread.html', {'form': form, 'community': community})


@login_required
def thread_detail(request, pk):
    thread = get_object_or_404(Thread, pk=pk)
    posts = thread.posts.all()
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.thread = thread
            post.creator = request.user
            post.save()
            return redirect('communities:thread_detail', pk=thread.pk) # Redirect to clear form
    else:
        form = PostForm()
    return render(request, 'communities/thread_detail.html', {'thread': thread, 'posts': posts, 'form': form})

@login_required
def add_post(request, thread_pk): # This view is called via the form on thread_detail
    thread = get_object_or_404(Thread, pk=thread_pk)
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.thread = thread
            post.creator = request.user
            post.save()
            return redirect('communities:thread_detail', pk=thread.pk)
    return redirect('communities:thread_detail', pk=thread_pk) # Should ideally not be accessed directly