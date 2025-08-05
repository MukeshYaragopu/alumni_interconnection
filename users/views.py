# users/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q # This import is crucial for search
from django.contrib.auth import logout # Import the logout function
from .forms import CustomUserCreationForm, AlumniProfileForm, StudentProfileUpdateForm, AlumniProfileUpdateForm, UserUpdateForm

from .forms import CustomUserCreationForm, AlumniProfileForm, StudentProfileUpdateForm, AlumniProfileUpdateForm
from .models import CustomUser, AlumniProfile, StudentProfile

def register(request):
    if request.method == 'POST':
        user_form = CustomUserCreationForm(request.POST)
        alumni_profile_form = AlumniProfileForm(request.POST) 

        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.save()
            
            if user.user_type == 'alumni':
                if alumni_profile_form.is_valid():
                    alumni_profile = alumni_profile_form.save(commit=False)
                    alumni_profile.user = user
                    alumni_profile.save()
                # else:
                # Handle case where alumni form is invalid
            
            return redirect('users:login')
    else:
        user_form = CustomUserCreationForm()
        alumni_profile_form = AlumniProfileForm()

    return render(request, 'users/register.html', {
        'user_form': user_form,
        'alumni_profile_form': alumni_profile_form,
    })

@login_required
def user_profile(request):
    user = request.user
    profile = None
    if user.user_type == 'student' and hasattr(user, 'student_profile'):
        profile = user.student_profile
    elif user.user_type == 'alumni' and hasattr(user, 'alumni_profile'):
        profile = user.alumni_profile
    return render(request, 'users/profile.html', {'user': user, 'profile': profile})

@login_required
def alumni_detail(request, pk):
    alumni_user = get_object_or_404(CustomUser, pk=pk, user_type='alumni')
    alumni_profile = get_object_or_404(AlumniProfile, user=alumni_user)
    return render(request, 'users/alumni_detail.html', {'alumni_user': alumni_user, 'alumni_profile': alumni_profile})

@login_required
def student_detail(request, pk):
    student_user = get_object_or_404(CustomUser, pk=pk, user_type='student')
    student_profile = get_object_or_404(StudentProfile, user=student_user)
    return render(request, 'users/student_detail.html', {'student_user': student_user, 'student_profile': student_profile})

# users/views.py
# ... other views ...

@login_required
def browse_alumni(request):
    alumni = CustomUser.objects.filter(user_type='alumni').exclude(id=request.user.id).select_related('alumni_profile')
    query = request.GET.get('q')
    if query:
        alumni = alumni.filter(
            Q(name__icontains=query) |
            Q(alumni_profile__current_company__icontains=query) |
            Q(alumni_profile__position__icontains=query) |
            Q(alumni_profile__industry__icontains=query)
        ).distinct()
    return render(request, 'users/browse_alumni.html', {'alumni': alumni})

@login_required
def browse_students(request):
    students = CustomUser.objects.filter(user_type='student').exclude(id=request.user.id).select_related('student_profile')
    query = request.GET.get('q')
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(student_profile__major__icontains=query)
        ).distinct()
    return render(request, 'users/browse_students.html', {'students': students})

# ... rest of your views ...
# ... other views ...

# users/views.py
# ... all imports ...
# users/views.py
# ... all imports ...

@login_required
def profile_update(request):
    user_form = UserUpdateForm(instance=request.user)
    profile_form = None

    if request.user.user_type == 'student':
        profile_form = StudentProfileUpdateForm(instance=request.user.student_profile)
    elif request.user.user_type == 'alumni':
        profile_form = AlumniProfileUpdateForm(instance=request.user.alumni_profile)

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        if request.user.user_type == 'student':
            profile_form = StudentProfileUpdateForm(request.POST, request.FILES, instance=request.user.student_profile)
        elif request.user.user_type == 'alumni':
            profile_form = AlumniProfileUpdateForm(request.POST, request.FILES, instance=request.user.alumni_profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('users:profile')

    return render(request, 'users/profile_update.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

# Custom logout view
def custom_logout(request):
    logout(request)
    return redirect('home')