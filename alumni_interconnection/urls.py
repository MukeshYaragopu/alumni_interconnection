# alumni_interconnection/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import TemplateView # Import this line
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')), # Include URLs from the users app
    path('communities/', include('communities.urls')), # Include URLs from the communities app
    path('chat/', include('chat.urls')), # Include URLs from the chat app
    path('jobs/', include('jobs.urls')), 
    path('notifications/', include('notifications.urls')),

    path('', TemplateView.as_view(template_name='home.html'), name='home'), # This is our new home page
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)