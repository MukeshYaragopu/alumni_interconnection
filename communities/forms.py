# communities/forms.py
from django import forms
from .models import Community, Thread, Post

class CommunityForm(forms.ModelForm):
    class Meta:
        model = Community
        fields = ['name', 'description']

class ThreadForm(forms.ModelForm):
    class Meta:
        model = Thread
        fields = ['title'] # Creator and community are set in the view

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content'] # Creator and thread are set in the view