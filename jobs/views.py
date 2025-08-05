# jobs/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Job
from notifications.models import Notification # New import
from users.models import CustomUser # New import
from .forms import JobForm

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

@login_required
def job_create(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()

            # Create notifications for all users
            all_users = CustomUser.objects.all()
            for user in all_users:
                Notification.objects.create(
                    user=user,
                    message=f"A new job has been posted: '{job.title}'",
                    link=f"/jobs/" # This will link to the job list page
                )

            return redirect('jobs:list')
    else:
        form = JobForm()

    return render(request, 'jobs/job_form.html', {'form': form})