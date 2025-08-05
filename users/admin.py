# users/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, StudentProfile, AlumniProfile

class CustomUserAdmin(UserAdmin):
    # Add 'user_type' to the list of fields displayed in the admin
    list_display = UserAdmin.list_display + ('user_type', 'college_id',)
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('user_type', 'college_id',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('user_type', 'college_id',)}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(StudentProfile)
admin.site.register(AlumniProfile)