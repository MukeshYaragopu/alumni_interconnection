# users/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser, AlumniProfile, StudentProfile

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('name',  'email', 'user_type', 'college_id',) # Added 'name'

class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = UserChangeForm.Meta.fields

class AlumniProfileForm(forms.ModelForm):
    class Meta:
        model = AlumniProfile
        fields = ['college_name',  'graduation_year', 'current_company', 'position', 'industry', 'linkedin_url', 'bio']

class StudentProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ['major', 'year_of_study', 'interests', 'bio', 'profile_picture']

class AlumniProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = AlumniProfile
        fields = ['college_name', 'graduation_year', 'current_company', 'position', 'industry', 'linkedin_url', 'bio', 'profile_picture']

# users/forms.py
# ... other imports ...

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['name'] # Add other user-related fields if needed