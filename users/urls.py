# users/urls.py
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views # Import views from the current app
from django.contrib.auth import views as auth_views # Django's built-in auth views

app_name = 'users' # Namespace for URLs

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('profile/', views.user_profile, name='profile'),
    path('alumni/<int:pk>/', views.alumni_detail, name='alumni_detail'),
    path('student/<int:pk>/', views.student_detail, name='student_detail'),
    path('browse-alumni/', views.browse_alumni, name='browse_alumni'),
    path('browse-students/', views.browse_students, name='browse_students'),
    path('profile/', views.user_profile, name='profile'),
    path('profile/update/', views.profile_update, name='profile_update'),
     path('password_change/', auth_views.PasswordChangeView.as_view(template_name='users/password_change_form.html'), name='password_change'),
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='users/password_change_done.html'), name='password_change_done'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)