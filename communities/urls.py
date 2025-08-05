# communities/urls.py
from django.urls import path
from . import views

app_name = 'communities'

urlpatterns = [
    path('', views.community_list, name='list'),
    path('<int:pk>/', views.community_detail, name='detail'),
    path('<int:community_pk>/create_thread/', views.create_thread, name='create_thread'),
    path('thread/<int:pk>/', views.thread_detail, name='thread_detail'),
    path('thread/<int:thread_pk>/add_post/', views.add_post, name='add_post'),
]